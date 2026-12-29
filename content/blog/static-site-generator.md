---
title: What Is a Static Site Generator?
description: >-
  A static site generator compiles Markdown and templates into HTML, CSS, and
  JavaScript before deployment. Learn how builds work, benefits, and trade offs.
date: '2026-11-16T08:58:17.908Z'
draft: false
keywords:
  - what is a static site generator
  - static site generator
  - ssg explained
  - how static sites work
  - pre rendered html
tags:
  - ssg
  - lightcms
  - hugo
  - astro
  - jamstack
slug: static-site-generator
image: >-
  https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-4cbd75.webp
---
A static site generator (SSG) compiles content files, templates, and assets into static HTML, CSS, and JavaScript before deployment. Instead of rendering each page on every request dynamically, the build step produces files that a CDN or web server can deliver directly.

## How a static site generator works

```text
Content (Markdown + front matter)
Templates and components
Assets and configuration
        │
        ▼
    SSG build
        │
        ▼
 public/ or dist/
        │
        ▼
 CDN / static host
```

A typical static site generator does a few things:

1. **Reads content:** Parses Markdown and frontmatter metadata such as title, date, tags, and draft status.
2. **Applies templates:** Maps content to layouts for pages, lists, taxonomies, and feeds.
3. **Generates output:** Writes HTML pages, RSS feeds, sitemaps, and search indexes.
4. **Copies assets:** Moves images, fonts, and static files into the output directory.

## Benefits and trade offs


| Benefit                 | Why it matters                                | Trade off                                               |
| :----------------------- | :--------------------------------------------- | :------------------------------------------------------- |
| Fast delivery           | Prebuilt files can be served from a CDN cache | A build step is required after each change              |
| Smaller runtime surface | No runtime or database needed for pages       | Dynamic features need APIs or JavaScript in the browser |
| Portability             | Content often lives as plain Markdown files   | Template and plugin ecosystems vary by generator        |


Static site generators work well for blogs, documentation, and portfolio sites. They are less suitable when every request needs personalized rendering on the server or live database queries.

## Common static site generators

Popular SSGs include Astro, Hugo, Zola, Eleventy, Jekyll, and SvelteKit in static mode. For a comparison, see [Best Static Site Generators in 2027](/blog/best-static-site-generators/).

![static site generator](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-4cbd75.webp)

## Where a git based CMS fits

An SSG handles rendering, and a git based CMS handles authoring by giving editors a browser interface that commits Markdown to the repository. This keeps delivery static while making content editing accessible to people who are not developers. See [What Is LightCMS?](/blog/what-is-lightcms/) for an example.

[Learn how to build a greener web with static site generators.](https://blogs.lightcms.me/blog/greener-web-static-sites/)
