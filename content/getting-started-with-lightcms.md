---
title: Getting Started with LightCMS
description: "Learn how to get started with LightCMS, connect your GitHub account and repository, configure front matter and assets, and verify your static site deploys."
date: "2026-11-22T11:47:03Z"
tags:
  - lightcms
  - git
  - github
  - static-sites
draft: false
slug: getting-started-with-lightcms
keywords:
  - getting started with lightcms
  - lightcms setup guide
  - connect github to lightcms
  - static site publishing
  - lightcms tutorial
image: >-
  https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/cover-getting-started-with-lightcms.webp
---

[LightCMS](https://www.lightcms.me) is a Git based content management system (CMS) for static sites.

Edit Markdown files and front matter directly in your browser. When you publish, LightCMS commits the changes to Git and your existing build and deployment pipeline handles the rest.

## Prerequisites

- A GitHub account.
- A static site deployment pipeline such as GitHub Actions, Cloudflare Pages, Netlify, or Vercel.
- LightCMS bot installed into the static site repo.

## Setup steps

1. Sign up with your GitHub account at [LightCMS](https://www.lightcms.me).
2. Give the [LightCMS](https://www.lightcms.me) bot access to the repository that holds your site content, or create one from a starter template.
3. Create or edit a post, then save your changes.
4. Publish the change, then check that your CI/CD pipeline builds and deploys the site.

## What to verify after setup

| Check           | Expected result                                                                                  |
| :-------------- | :----------------------------------------------------------------------------------------------- |
| Content path    | LightCMS reads and writes the Markdown files to the path you have chosen                         |
| Front matter    | Required fields match your SSG theme/templates                                                   |
| Assets          | Images are converted to WebP and stored alongside your content in the repository.               |
| Deploy pipeline | Commits trigger a build pipeline to rebuild the site.                                            |
| Draft behavior  | Draft posts behave as expected in your SSG                                                       |
