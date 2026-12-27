---
title: What Is LightCMS?
description: "LightCMS is a Git based CMS with a visual editor. It commits plain Markdown to your repository and triggers deployment through your existing CI/CD pipeline."
date: "2026-10-16T09:00:00Z"
draft: false
tags:
  - lightcms
  - cms
  - git
  - markdown
slug: what-is-lightcms
image: >-
  https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-82b97a.webp
keywords:
  - what is lightcms
  - lightcms cms
  - git based cms
  - visual markdown editor
  - static site content management
---

[LightCMS](https://www.lightcms.me/) lets you write in a visual browser editor while keeping content as Markdown files in Git. It commits the Markdown and front matter to your repository, and your existing CI/CD pipeline builds and deploys the site.

![lightcms](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-82b97a.webp)

## The problem LightCMS addresses

Static site generators simplify site building and deployment, but writing for them feels less convenient when you must edit raw Markdown, format front matter, or manually resolve Git conflicts.

LightCMS offers authors a visual editor and still stores content in Git, which appeals to teams needing Git ownership and review processes. This contrasts with database backed CMS platforms offering live collaboration features.

## How LightCMS publishes content

1. You sign in with your GitHub account.
2. Connect a repository containing Markdown content, which could be a site built with Astro, Hugo, Zola, 11ty, Jekyll, or Next.js.
3. Write content in the editor, which supports headings, links, tables, checklists, code blocks, and media.
4. Publish your changes. LightCMS formats the Markdown, updates front matter, and commits to your branch or opens a pull request for review.
5. Your existing CI/CD workflow, such as GitHub Actions, Cloudflare Pages, Vercel, or Netlify, builds and deploys the site.

Because publishing creates a standard Git commit, your site can still build from the repository if you stop using LightCMS.

## Technical profile

| Attribute             | LightCMS implementation                                                         |
| :-------------------- | :------------------------------------------------------------------------------ |
| Storage               | Git repository with Markdown files and front matter                             |
| Editor interface      | Visual editor in your browser                                                   |
| AI assistance         | In editor writing assistance                                                    |
| Voice transcription   | In editor dictation                                                             |
| Subscriber updates    | GitHub announcement integration via [Newsy](https://github.com/light-cms/newsy) |
| Licensing and hosting | Open source and self hostable                                                   |
| Portability           | Content remains in repository files you control                                 |

## When LightCMS is not the right fit

LightCMS fits sites that keep their content in Git and already use CI/CD to publish. Consider a different tool if:

- You need runtime relational queries, per user permissions, or a content API; a database backed headless CMS such as Payload or Strapi is a better fit.
- You want one service to both edit and host a public site; LightCMS handles editing, while Cloudflare Pages, Vercel, Netlify, or S3 serves the built output.
- You need a tool to render HTML templates; LightCMS does not build sites, so a static site generator such as Hugo, Astro, or Zola handles the build.

If you are interested in Git based content management and a visual editor, connect a test repository and confirm that LightCMS writes front matter and Markdown in the format your static site generator expects.
