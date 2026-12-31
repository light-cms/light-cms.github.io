#!/usr/bin/env python3
"""Normalize translated Markdown front matter so Zola can parse it.

Crowdin/AI translations occasionally turn non-translatable front matter
values (booleans, dates) into localized strings. This script resyncs the
machine-sensitive fields from the English source file and coerces any stray
localized boolean words back to true/false.
"""
import argparse
import glob
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_CONTENT = os.path.join(ROOT, "content")
STAGE_LINKS = ("zola.toml", "templates", "themes", "static", "i18n")

BOOL_WORDS = {
    "falsch": "false", "falso": "false", "Falso": "false", "Faux": "false",
    "ложь": "false", "false": "false",
    "wahr": "true", "verdadero": "true", "vrai": "true", "истина": "true",
    "true": "true",
}

FIELDS_TO_SYNC = ("draft", "date", "updated", "template", "page_template", "sort_by")
BLOCK_FIELDS_TO_SYNC = ("taxonomies",)
LEGACY_BLOCK_FIELDS_TO_DROP = ("tags",)

TOP_LEVEL_KEY_RE = re.compile(r"^([A-Za-z_][\w.-]*):")

RAW_INNER_RE = re.compile(r"\{% raw %\}(.*?)\{% endraw %\}", re.S)
FENCED_BLOCK_RE = re.compile(r"```[^\n]*\n.*?```", re.S)


def resync_last_code_block(text, en_text):
    """Replace the last fenced code block with the English version.

    The CI workflow block is the last fenced block and contains raw tags
    that Crowdin frequently mangles. Resyncing the whole block keeps the
    example valid and consistent with the source.
    """
    en_blocks = FENCED_BLOCK_RE.findall(en_text)
    tr_blocks = FENCED_BLOCK_RE.findall(text)
    if not en_blocks or not tr_blocks:
        return text
    # Replace the last occurrence in text.
    last_en = en_blocks[-1]
    # find last match position in text
    matches = list(FENCED_BLOCK_RE.finditer(text))
    if not matches:
        return text
    m = matches[-1]
    return text[:m.start()] + last_en + text[m.end():]


def english_path(translated_path):
    dirname = os.path.dirname(translated_path)
    basename = os.path.basename(translated_path)
    stem = basename[:-3]  # strip .md
    parts = stem.split(".")
    if len(parts) < 2:
        return None
    en_stem = parts[0]
    en_path = os.path.join(dirname, en_stem + ".md")
    return en_path if os.path.exists(en_path) else None


def raw_field(path, field):
    for line in open(path, encoding="utf-8"):
        m = re.match(r"^" + field + r":\s*(.*)$", line)
        if m:
            return line.rstrip("\n")
    return None


def extract_yaml_blocks(fm_lines, keys):
    """Extract multi-line top-level YAML blocks for the given key names."""
    blocks = {}
    i = 0
    while i < len(fm_lines):
        m = TOP_LEVEL_KEY_RE.match(fm_lines[i])
        if m and m.group(1) in keys:
            key = m.group(1)
            j = i + 1
            while j < len(fm_lines):
                if fm_lines[j].strip() != "" and TOP_LEVEL_KEY_RE.match(fm_lines[j]):
                    break
                j += 1
            while j - 1 > i and fm_lines[j - 1].strip() == "":
                j -= 1
            blocks[key] = fm_lines[i:j]
            i = j
            continue
        i += 1
    return blocks


def sync_front_matter_blocks(text, en_text):
    """Sync multi-line taxonomy blocks from English source into translated front matter."""
    m = re.match(r"^(---\n)(.*?)(\n---\n)", text, re.S)
    en_m = re.match(r"^(---\n)(.*?)(\n---\n)", en_text, re.S)
    if not m or not en_m:
        return text

    en_blocks = extract_yaml_blocks(en_m.group(2).split("\n"), BLOCK_FIELDS_TO_SYNC)
    if not en_blocks:
        return text

    drop_keys = set(BLOCK_FIELDS_TO_SYNC) | set(LEGACY_BLOCK_FIELDS_TO_DROP)
    fm_lines = m.group(2).split("\n")
    out = []
    inserted = set()
    i = 0
    while i < len(fm_lines):
        km = TOP_LEVEL_KEY_RE.match(fm_lines[i])
        if km and km.group(1) in drop_keys:
            key = km.group(1)
            j = i + 1
            while j < len(fm_lines):
                if fm_lines[j].strip() != "" and TOP_LEVEL_KEY_RE.match(fm_lines[j]):
                    break
                j += 1
            if key in en_blocks and key not in inserted:
                out.extend(en_blocks[key])
                inserted.add(key)
            elif key in LEGACY_BLOCK_FIELDS_TO_DROP and "taxonomies" in en_blocks and "taxonomies" not in inserted:
                out.extend(en_blocks["taxonomies"])
                inserted.add("taxonomies")
            i = j
            continue
        out.append(fm_lines[i])
        i += 1

    for key, block in en_blocks.items():
        if key not in inserted:
            out.extend(block)

    return m.group(1) + "\n".join(out) + m.group(3) + text[m.end():]


def normalize_front_matter(text):
    m = re.match(r"^(---\n)(.*?)(\n---\n)", text, re.S)
    if not m:
        return text
    prefix, fm, suffix = m.group(1), m.group(2), m.group(3)
    rest = text[m.end():]
    lines = fm.split("\n")
    new = []
    for line in lines:
        mm = re.match(r"^(\s*[\w-]+:\s*)(\S+)\s*$", line)
        if mm and mm.group(2) in BOOL_WORDS:
            line = mm.group(1) + BOOL_WORDS[mm.group(2)]
        new.append(line)
    return prefix + "\n".join(new) + suffix + rest


def repair_raw_blocks(text, en_text):
    """Resync {% raw %}...{% endraw %} blocks from the English source.

    Crowdin translations occasionally mangle the raw tags (dangling endraw,
    duplicated inner content, whitespace inside braces) while the protected
    expression itself survives untranslated. Strip every existing raw/endraw
    tag, canonicalize any mangled expression variants, collapse duplicates,
    then re-wrap each English raw-block inner content wherever it appears.
    """
    text = text.replace("{% raw %}", "").replace("{% endraw %}", "")

    # Canonicalize mangled variants of protected expressions.
    for ident in ("runner.os", "secrets.SURGE_TOKEN"):
        pattern = re.compile(r"\$?\s*\{\{\s*" + re.escape(ident) + r"\s*\}\}")
        text = pattern.sub("${{ " + ident + " }}", text)
    for ident in ("custom.hey1", "custom.hey2"):
        pattern = re.compile(r"\{\{\s*" + re.escape(ident) + r"\s*\}\}")
        text = pattern.sub("{{" + ident + "}}", text)

    # Collapse adjacent duplicate expressions introduced by translation.
    text = re.sub(r"(\$\{\{\s*[\w.]+\s*\}\})\s*\1", r"\1", text)
    text = re.sub(r"(\{\{\s*custom\.\w+\s*\}\})\s*\1", r"\1", text)

    for inner in dict.fromkeys(RAW_INNER_RE.findall(en_text)):
        text = text.replace(inner, "{% raw %}" + inner + "{% endraw %}")
    return text


def nest_flat_tags(text):
    """Move top-level Hugo-style `tags:` under `taxonomies:` for Zola."""
    m = re.match(r"^(---\n)(.*?)(\n---\n)", text, re.S)
    if not m:
        return text
    fm_lines = m.group(2).split("\n")
    if any(TOP_LEVEL_KEY_RE.match(l) and TOP_LEVEL_KEY_RE.match(l).group(1) == "taxonomies" for l in fm_lines):
        return text

    out = []
    i = 0
    converted = False
    while i < len(fm_lines):
        line = fm_lines[i]
        if re.match(r"^tags:\s*$", line):
            j = i + 1
            items = []
            while j < len(fm_lines) and (re.match(r"^[ \t]+-\s+", fm_lines[j]) or fm_lines[j].strip() == ""):
                if fm_lines[j].strip() != "":
                    items.append("  " + fm_lines[j].rstrip())
                j += 1
            if items:
                out.append("taxonomies:")
                out.append("  tags:")
                out.extend(items)
                converted = True
                i = j
                continue
        elif re.match(r"^tags:\s*\S", line):
            out.append("taxonomies:")
            out.append("  " + line)
            converted = True
            i += 1
            continue
        out.append(line)
        i += 1

    if not converted:
        return text
    return m.group(1) + "\n".join(out) + m.group(3) + text[m.end():]


def _link_or_copy(src, dst):
    try:
        os.link(src, dst)
    except OSError:
        shutil.copy2(src, dst)


def stage_zola_root(stage_dir):
    """Create a staged Zola project root with normalized content/."""
    stage_dir = os.path.abspath(stage_dir)
    os.makedirs(stage_dir, exist_ok=True)
    for name in STAGE_LINKS:
        src = os.path.join(ROOT, name)
        dst = os.path.join(stage_dir, name)
        if os.path.islink(dst) or os.path.isfile(dst):
            os.unlink(dst)
        elif os.path.isdir(dst):
            shutil.rmtree(dst)
        if os.path.isfile(src):
            _link_or_copy(src, dst)
        elif os.path.isdir(src):
            shutil.copytree(
                src,
                dst,
                copy_function=_link_or_copy,
                ignore=shutil.ignore_patterns(".git"),
            )

    dst_content = os.path.join(stage_dir, "content")
    if os.path.exists(dst_content):
        shutil.rmtree(dst_content)
    shutil.copytree(DEFAULT_CONTENT, dst_content)
    return dst_content


def normalize_directory(content_dir, nest_source_tags=False):
    paths = sorted(glob.glob(os.path.join(content_dir, "**", "*.md"), recursive=True))

    # First pass: normalize English source files (so translated files sync from them).
    for path in paths:
        if english_path(path):
            continue
        text = open(path, encoding="utf-8").read()
        new = normalize_front_matter(text)
        if nest_source_tags:
            new = nest_flat_tags(new)
        if new != text:
            open(path, "w", encoding="utf-8").write(new)

    # Second pass: sync and normalize translated files.
    for path in paths:
        en = english_path(path)
        if not en:
            continue
        en_text = open(en, encoding="utf-8").read()
        lines = open(path, encoding="utf-8").read().split("\n")
        en_values = {f: raw_field(en, f) for f in FIELDS_TO_SYNC}
        out = []
        for line in lines:
            replaced = False
            for f in FIELDS_TO_SYNC:
                if re.match(r"^" + f + r":", line) and en_values.get(f):
                    out.append(en_values[f])
                    replaced = True
                    break
            if not replaced:
                out.append(line)
        text = "\n".join(out)
        text = sync_front_matter_blocks(text, en_text)
        text = normalize_front_matter(text)
        text = repair_raw_blocks(text, en_text)
        text = resync_last_code_block(text, en_text)
        open(path, "w", encoding="utf-8").write(text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--stage",
        metavar="DIR",
        help="Stage a Zola build root in DIR and nest flat `tags:` under `taxonomies:` without modifying tracked content/.",
    )
    args = parser.parse_args()

    if args.stage:
        staged_content = stage_zola_root(args.stage)
        normalize_directory(staged_content, nest_source_tags=True)
    else:
        normalize_directory(DEFAULT_CONTENT, nest_source_tags=False)


if __name__ == "__main__":
    main()
