---
title: "LightCMS Git based content management for static sites"
description: "LightCMS is a lightweight Git based CMS for static sites. Write Markdown in a browser editor, review changes in Git, and deploy via your CI/CD pipeline."
extra:
  keywords:
    - lightcms
    - git based cms
    - static site cms
    - markdown editor
    - static site generators
---

[LightCMS](https://www.lightcms.me) is a content management system for static site generators. It keeps your content as Markdown in Git, where you can edit it in a browser, review changes, and publish through the CI/CD pipeline you already use.

## What you can do with LightCMS

| Capability           | How it works                                                                                       |
| :------------------- | :------------------------------------------------------------------------------------------------- |
| Visual editing       | Write and edit Markdown in your browser.                                                           |
| Git based publishing | Save changes as commits in a Git repository rather than in a database, making each step reviewable. |
| Review               | Use branches, pull requests, and Git history to review changes.                                    |
| Reader updates       | Send updates through GitHub workflows with tools like [Newsy](https://github.com/light-cms/newsy). |

### How publishing works

1. Sign in with GitHub.
2. Choose the repository that holds your site content.
3. Write or edit a post in the browser, including any front matter your site needs.
4. Publish the change to Git.
5. Let your existing pipeline, such as GitHub Actions, Cloudflare Pages, Vercel, or Netlify, build and deploy the site.

## Start with these guides

- [Git based CMS vs. Traditional CMS](/blog/git-cms-vs-traditional-cms/) covers trade offs between Git based and dynamic CMS.
- [Configuring Your Repository and CI/CD](/blog/configuring-your-repository-cicd/) explains how to connect a repository and deploy your own [LightCMS](https://github.com/light-cms/lightcms) instance.
- [Newsletter Automation Without a Paid Subscription](/blog/newsletter-automation/) describes GitHub based reader updates.

## Comparisons and architecture

- [Git CMS vs. Traditional CMS](/blog/git-cms-vs-traditional-cms/)
- [Static vs. Dynamic Sites](/blog/static-vs-dynamic/)
- [Astro vs. Hugo](/blog/astro-vs-hugo/)
- [Cloudflare Pages vs. Vercel](/blog/cloudflare-pages-vs-vercel/)
- [Top Git based CMS Platforms](/comparison/top-git-cms/)
