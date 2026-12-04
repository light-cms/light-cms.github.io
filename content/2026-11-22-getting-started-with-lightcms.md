---
title: Getting Started with LightCMS
description: >-
  Learn how to get started with LightCMS, connect your GitHub account, and begin
  writing with a static site generator.
date: '2026-11-22T11:47:03Z'
taxonomies:
  tags:
    - lightcms
    - git
    - github
    - static-sites
draft: false
---
[LightCMS](https://lightcms.me) Is a git based content management system(cms) for static sites. 

Edit Markdown files with front matter schema directly in your browser, then commit the changes to GitHub. Your existing build and deployment pipeline will automatically handle the rest.

### Before you start

What you need to get started:

- A GitHub account.
- A static site deployment pipeline such as GitHub Actions, Cloudflare Pages, Netlify, or Vercel.
- Lightcms bot installed into the static site repo.

### Set up steps

1. Sign in with a provider LightCMS supports.
2. Give [LightCMS](https://lightcms.me) Access to the repository that holds your site content.
3. Choose where your posts, pages, and assets live.
4. Create or edit a post, including the front matter your site generator needs.
5. Publish the change, then check that your CI/CD pipeline builds and deploys the site.

## What to verify after setup


| Check           | Expected result                                      |
| :--------------- | :---------------------------------------------------- |
| Content path    | LightCMS reads and writes the correct Markdown files |
| Front matter    | Required fields match your SSG theme/templates       |
| Assets          | Images upload to the expected static/media directory |
| Deploy pipeline | A commit triggers a successful site build            |
| Draft behavior  | Draft posts behave as expected in your SSG           |
