---
title: What Is Front Matter in Markdown?
description: "Front matter is YAML, TOML, or JSON metadata at the top of a Markdown file used for titles, dates, tags, and templates. Learn common fields and mistakes."
date: "2026-10-16T11:10:00Z"
draft: false
tags:
  - markdown
  - explainers
  - static-sites
  - cms
slug: what-is-front-matter
image: >-
  https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-df5fe8.webp
keywords:
  - what is front matter
  - markdown front matter
  - yaml front matter
  - static site metadata
  - front matter fields
---

Front matter is a metadata block at the top of a content file that describes the page to a static site generator. It typically contains fields such as title, description, date, tags, draft status, and template information.

![frontmatter](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-df5fe8.webp)

## Common front matter schemas

Most static site generators support YAML front matter, and some also support TOML or JSON.

```md
---
title: "Notes on Static Site Generators"
description: "A short summary used in metadata and previews."
date: 2026-10-16T09:00:00Z
draft: false
tags:
  - static-sites
  - tooling
---
```

The metadata sits between delimiters at the top of the file. The Markdown body follows below it.

## What front matter controls

| Field         | Common use                      | Build impact                                    |
| :------------ | :------------------------------ | :---------------------------------------------- |
| `title`       | Page title and heading          | Missing titles can break templates or listings  |
| `date`        | Sorting and publishing metadata | Invalid dates can cause build errors.           |
| `draft`       | Draft/published state           | Drafts may be excluded from production builds.  |
| `tags`        | Taxonomy pages and filters      | Invalid structure can break taxonomy generation |
| `slug`        | URL path override               | Can change canonical URLs                       |
| `description` | Metadata and previews           | Affects snippets and social previews            |

## Common mistakes

Front matter errors are a frequent cause of static site build failures. Common problems include invalid YAML indentation, incorrect date formats, missing quotes for special characters, and inconsistent field names across files.

A Git based CMS can reduce these errors by exposing front matter as form fields and validating values before saving. Even with a visual editor, keep the underlying front matter schema consistent across your content repository.

Front matter is metadata written in Markdown. For the underlying syntax, see [What Is Markdown?](/blog/what-is-markdown/).
