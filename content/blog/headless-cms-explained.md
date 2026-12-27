---
title: "What Is a Headless CMS?"
description: "A headless CMS stores content separately from presentation and delivers it through APIs or build time data. Learn how it works and where Git tools fit."

date: 2026-10-14T15:10:00Z
draft: false
tags:
  - headless
  - cms
  - api
slug: headless-cms-explained
keywords:
  - what is a headless cms
  - headless cms definition
  - content api
  - headless architecture
  - cms for websites and apps
image: >-
  https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/cover-headless-cms-explained.webp
---

A headless CMS separates content management from content presentation. Editors manage content in one system, and developers deliver that content to a website, app, or other frontend through an API or build process. The "headless" part means the CMS does not control the final rendering layer.

## How a headless CMS works

A traditional CMS often combines content storage, editing, templates, and page rendering in one application. A headless CMS focuses on content storage and delivery.

1. Editors create content: The CMS provides an admin interface and content model.
2. Content is stored centrally: The CMS stores structured content in a database or repository.
3. Frontends fetch content: A website, mobile app, or other client retrieves content through an API or during a build.
4. Presentation is separate: The frontend decides how to render the content.

| Model            | Content storage | Delivery                  | Typical fit                                             |
| :--------------- | :-------------- | :------------------------ | :------------------------------------------------------ |
| Traditional CMS  | Database        | Rendered by CMS runtime   | Simple sites managed in one system                      |
| API headless CMS | Database        | REST/GraphQL API          | Content for multiple channels, apps, and complex models |
| Git based CMS    | Files in Git    | Build output/static files | Static sites, docs, editorial workflows                 |

## Benefits and trade offs

Headless CMS platforms are useful when the same content needs to reach multiple frontends or when frontend teams want full control over rendering. They can also introduce operational complexity: you manage a content service, API schema, frontend integration, and deployment pipeline.

Common trade offs include:

- Flexibility vs. complexity: You gain frontend freedom, but you build more of the delivery stack.
- Structured content vs. writing flow: Structured models are powerful, but they can feel rigid for extended writing.
- Vendor/API dependency: Hosted platforms may create migration work if your content model or API is proprietary.

## Where Git based CMS tools fit

A Git based CMS can support headless style delivery when content is stored as files and consumed by a static site generator or build process. The key difference is storage: content lives in a Git repository instead of a managed database API.

This model works well for blogs, documentation, and marketing sites where content portability and Git history matter. For applications with complex relationships and live delivery across multiple channels, a headless CMS with an API may be a better fit.

For a direct comparison, see [Headless vs. Git based CMS](/blog/headless-vs-git-based-cms/) and [What Is a Static Site Generator?](/blog/what-is-a-static-site-generator/).
