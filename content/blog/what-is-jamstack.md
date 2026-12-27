---
title: What Is the Jamstack?
description: "Jamstack is a web architecture that serves prebuilt markup, uses APIs for dynamic features, and adds JavaScript for interactivity. See how the pieces fit."
date: '2026-10-14T14:10:00Z'
draft: false
tags:
  - jamstack
  - architecture
  - static-sites
  - api
keywords:
  - what is jamstack
  - jamstack architecture
  - static sites and apis
  - prebuilt markup
  - modern web architecture
slug: what-is-jamstack
image: >-
  https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/cover-what-is-jamstack.webp
---
Jamstack is a web architecture that combines prebuilt markup, APIs, and JavaScript. Instead of rendering every page from an application server on each request, a Jamstack site serves prebuilt files from a CDN and uses APIs or JavaScript in the browser for dynamic features.

## The three parts of Jamstack


| Category   | Description                                                       | Typical Use Cases                                               |
| ---------- | ----------------------------------------------------------------- | --------------------------------------------------------------- |
| Markup     | Pre generated HTML produced at build time                         | Output from static site generators                              |
| APIs       | Server side functionality accessed beyond the initial page render | Forms, search, payment processing, authentication               |
| JavaScript | Client side interactivity within the browser                      | Search interfaces, commenting systems, personalization features |


The architecture is not the same as "no JavaScript" or "no dynamic behavior." It means the default delivery path is prebuilt and cached, while dynamic behavior is added deliberately.

## Why teams use Jamstack

Jamstack sites offer speed, caching, and operational simplicity for content focused projects. Content changes trigger builds and deployments produce immutable assets, making them a natural fit for Git based workflows.

However, you often need external services, serverless functions, or hybrid rendering to handle things like authentication, previews, personalization, and live data, which adds complexity.

## Jamstack in modern practice

Modern web frameworks increasingly blur the distinction between static and dynamic rendering. Tools such as Astro, Next.js, and SvelteKit let you prerender selected routes while handling others dynamically. As a result, Jamstack is no longer a rigid rule but a pragmatic default: pre build wherever possible and rely on dynamic services only when needed.

Jamstack is an architecture, and the next questions are usually about its pieces. [Static vs. Dynamic Sites](/blog/static-vs-dynamic/) explains the runtime trade off, and [What Is a Static Site Generator?](/blog/what-is-a-static-site-generator/) covers the build tool at the center of it.
