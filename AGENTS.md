[skills](https://gitgud.io/pratyay360/skill)

[site](https://www.lightcms.me)

[blog](https://blogs.lightcms.me)

This is the docs site for LightCMS, a lightweight content management system. The documentation is organized into several sections, including installation, configuration, usage, and troubleshooting.

Review each file in the `./content/*` directories to ensure the content is clear, well-structured, grammatically correct, and useful to readers.

Also, check for duplicate content and remove the duplicates to maintain a clean and organized documentation structure.

Follow the project's style [guidelines](hthttps://gitgud.io/pratyay360/skill).
SEO optimization is also important, so check for the inclusion of at least 3 relevant keywords, a meta description of 150-160 characters, and proper heading hierarchy (H1, H2, H3).

## Zola Build & Tags Conventions
- Keep flat `tags:` in `content/**/*.md` untouched; LightCMS writes flat `tags:` and `crowdin.yml` excludes `tags`.
- Build, check, and serve via `mise run build`, `mise run check`, or `mise run serve` (defined in `mise.toml`), which run `scripts/normalize_content.py --stage .zola-build` to nest `tags:` under `taxonomies:` in `.zola-build/` without dirtying `content/`.
- Do not run `zola build` directly against the repo root for `/tags` output; run `zola --root .zola-build ...` after staging.
- Keep thin tag pages (`< 3` posts, marked `noindex` in `templates/partials/head.html`) excluded from `templates/sitemap.xml`.
