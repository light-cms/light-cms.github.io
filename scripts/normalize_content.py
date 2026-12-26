#!/usr/bin/env python3
"""Normalize translated Markdown front matter so Zola can parse it.

Crowdin/AI translations occasionally turn non-translatable front matter
values (booleans, dates) into localized strings. This script resyncs the
machine-sensitive fields from the English source file and coerces any stray
localized boolean words back to true/false.
"""
import os
import re
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

BOOL_WORDS = {
    "falsch": "false", "falso": "false", "Falso": "false", "Faux": "false",
    "ложь": "false", "false": "false",
    "wahr": "true", "verdadero": "true", "vrai": "true", "истина": "true",
    "true": "true",
}

FIELDS_TO_SYNC = ("draft", "date", "updated", "template", "page_template")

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


def main():
    for path in glob.glob(os.path.join(CONTENT, "**", "*.md"), recursive=True):
        en = english_path(path)
        if not en:
            # still normalize stray boolean words
            text = open(path, encoding="utf-8").read()
            new = normalize_front_matter(text)
            if new != text:
                open(path, "w", encoding="utf-8").write(new)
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
        text = normalize_front_matter(text)
        text = repair_raw_blocks(text, en_text)
        text = resync_last_code_block(text, en_text)
        open(path, "w", encoding="utf-8").write(text)


if __name__ == "__main__":
    main()
