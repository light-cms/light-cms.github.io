+++
title = "LightCMS Git based content crafting for Static Sites"
description = "LightCMS is a lightweight, Git based CMS for crafting and managing content for static sites."
+++



[LightCMS](https://www.lightcms.me) Is a content management system for static site generators. It keeps your content as Markdown in Git, where you can edit it in a browser, review changes, and publish through the CI/CD pipeline you already use.

## What you can do with LightCMS

| Capability           | How it works                                                                                       |
|:-------------------- |:-------------------------------------------------------------------------------------------------- |
| Visual editing       | Write and edit Markdown in your browser.                                                           |
| Git based publishing | Save changes as commits in git repository rather than in a database making each step re viewable.  |
| Review               | Use branches, pull requests, and Git history to review changes.                                    |
| Reader updates       | Send updates through GitHub workflows with tools like [Newsy](https://github.com/light-cms/newsy). |

### How publishing works

1. Sign in with GitHub.
2. Choose the repository that holds your site content.
3. Write or edit a post in the browser, including any front matter your site needs.
4. Publish the change to Git.
5. Let's your existing pipeline, such as GitHub Actions, Cloudflare Pages, Vercel, or Netlify, build, and deploy the site.

## Start with these guides

- [Why Git based publishing?](/blog/why-this/) Covers trade offs between Git based and dynamic CMS.
- [Self hosting LightCMS](/blog/selfhost/) Explains how to deploy your own instance of [lightcms](https://github.com/light-cms/lightcms).
- [How Newsy works](/blog/newsletter-automation/) Describes git based workflows.

## Comparisons and architecture

- [Git CMS vs. Traditional CMS](/blog/git-cms-vs-traditional-cms/)
- [Static vs. Dynamic Sites](/blog/static-vs-dynamic/)
- [Astro vs. Hugo](/blog/astro-vs-hugo-which-static-site-generator-should-you-use-in-2026/)
- [Cloudflare Pages vs. Vercel](/blog/cloudflare-pages-vs-vercel/)
- [Top Git based CMS Platforms](/comparison/top-git-cms/)
