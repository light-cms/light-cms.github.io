---
title: "Surge.sh Review: A CLI Deployment Platform"
description: "A hands on review of Surge.sh as a CLI first static deployment platform, covering custom domains, DNS records, pricing, and a sample CI/CD publishing workflow."
date: "2026-11-29T20:22:37Z"
draft: false
tags:
  - surge
  - lightcms
  - opensource
  - surge.sh
  - static
  - website
isCJKLanguage: false
headless: false
slug: surgesh-review
keywords:
  - lightcms review
  - lightcms user feedback
  - git based cms review
  - static site publishing feedback
  - lightcms experience
image: >-
  https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-43a381.webp
---

Static site generators make it easy to build fast, low maintenance websites. [Surge.sh](https://surge.sh/) adds a global CDN and a simple CLI for publishing the resulting files.

Surge’s global network of edge servers helps keep delivery fast for readers in different regions.

![surge.sh](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-43a381.webp "Surge.sh")

Surge’s free plan allows commercial use with generous hosting limits, and paid plans add more capacity and custom features.

![surge pricing](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-400cc4.webp)

A `.surge.sh` subdomain is fine for demos, but a custom domain is better for an established site.

Any static site generator can deploy to Surge. Add a `CNAME` file containing your domain, such as `blogs.lightcms.me`, to the directory you publish.

For a portfolio site, you might want `example.com` to point to your site. Apex domains need special handling:

| Host      | Record type    | Result                                                                            |
| :-------- | :------------- | :-------------------------------------------------------------------------------- |
| `@`       | `CNAME`        | Delegating an apex domain with CNAME is not recommended.                          |
| `www`     | `CNAME`        | You can delegate the `www` subdomain to a service with a CNAME record.            |

If you still prefer this approach, you can use a workaround by redirecting the apex domain (example.com) to [www.example.com](http://www.example.com).

```bash
.
├── blog
│   ├── CNAME
│   ├── makko.md
│   └── styles.css
├── makko.json
├── templates
│   ├── feed.html
│   └── post.html
└── web
    ├── CNAME
    ├── feed.atom
    ├── feed.json
    ├── feed.rss
    ├── index.html
    ├── makko.html
    ├── makko.md
    └── styles.css
```

Create a file `CNAME` preferably with the static directory.

> Replace `f4bdb05de2d85f25.surge.sh` with your own domain, such as `www.example.com`.

And change the configuration file of the SSG to reflect something like

```json
{
	"$schema": "https://makko.starlightnet.work/schema.json",
	"title": "My Makko blog!",
	"description": "My very own blog made with Makko!",
	"url": "https://f4bdb05de2d85f25.surge.sh",
	"paths": {
		"symlinks_enabled": false,
		"cleanup_mode": "none",
		"source": "blog/",
		"templates": "templates/",
		"output": "web/"
	},
	"feeds": {
		"html": "index.html",
		"atom": "feed.atom",
		"rss": "feed.rss",
		"json": "feed.json"
	},
	"custom": {
		"hey1": "You can add anything here, then reference it in your templates",
		"hey2": "or markdown files like this: {% raw %}{{custom.hey1}}, {{custom.hey2}}{% endraw %}",
		"note": "Any JSON input through STDIN will be overlaid on top of this."
	},
	"callbacks": {
		"on_change": null,
		"on_create": null,
		"on_delete": null,
		"on_modify": null
	},
	"hashes": {
		"meet-makko0": "rR80H5YlF1w"
	}
}
```

Ensure that you update the URL to match the configuration of your designated SSG (static site generator).

That is all it takes to publish the site.

```bash
makko . && surge publish ./web/
```

Here `./web` can be any output directory, such as `dist`. Automating the process with [mise](https://mise.jdx.dev/) keeps the build and deploy steps predictable and repeatable.

```verilog

        project: ./web/
         domain: f4bdb05de2d85f25.surge.sh
           size: 8 files, 13.8 KB
         upload: [=========================] 100%
            CDN: [=========================] 100%
     encryption: [=========================] 100%
          force: https

  ┌──────────┬────────────────────────────────────────────────────────────────┬─────────────────────┐
  │   CERT   │   *.surge.sh, surge.sh                                         │   auto-renew        │
  ├──────────┼────────────────────────────────────────────────────────────────┼─────────────────────┤
  │   DNS    │   using Surge Name Servers                                     │   geo-aware         │
  └──────────┴────────────────────────────────────────────────────────────────┴─────────────────────┘
  ┌──────────┬──────────────────┬───────────────────────┬─────────────────────┬─────────────┬───────┐
  │   HTTP   │   sfo.surge.sh   │   US, San Francisco   │   138.197.235.123   │   D.Ocean   │   ✔   │
  │   HTTP   │   lhr.surge.sh   │   GB, London          │   46.101.67.123     │   D.Ocean   │   ✔   │
  │   HTTP   │   yyz.surge.sh   │   CA, Toronto         │   159.203.50.177    │   D.Ocean   │   ✔   │
  │   HTTP   │   jfk.surge.sh   │   US, New York        │   159.203.159.100   │   D.Ocean   │   ✔   │
  │   HTTP   │   ams.surge.sh   │   NL, Amsterdam       │   188.166.132.94    │   D.Ocean   │   ✔   │
  │   HTTP   │   fra.surge.sh   │   DE, Frankfurt       │   138.68.112.220    │   D.Ocean   │   ✔   │
  │   HTTP   │   sgp.surge.sh   │   SG, Singapore       │   139.59.195.30     │   D.Ocean   │   ✔   │
  │   HTTP   │   blr.surge.sh   │   IN, Bangalore       │   139.59.50.135     │   D.Ocean   │   ✔   │
  │   HTTP   │   syd.surge.sh   │   AU, Sydney          │   45.76.126.95      │   Vultr     │   ✔   │
  │   HTTP   │   nrt.surge.sh   │   JP, Tokyo           │   172.104.96.133    │   Linode    │   ✔   │
  └──────────┴──────────────────┴───────────────────────┴─────────────────────┴─────────────┴───────┘
   Live preview ........................................... 1795987212694--f4bdb05de2d85f25.surge.sh
   Latest ........................................................ latest--f4bdb05de2d85f25.surge.sh
   Production ............................................................ f4bdb05de2d85f25.surge.sh

   Success! - Published to f4bdb05de2d85f25.surge.sh


```

By the way, if you’d like to use a custom domain such as `blogs.example.com`

put a `CNAME` record of

```bash

     CNAME     geo.surge.world
     A (apex)  138.197.235.123


```

Surge applies DNS and certificate changes asynchronously, so propagation can take a little time.

A A sample `mise.toml` for the build and deploy tasks: for the build and deploy tasks:

```toml
[tools]
"github:kristoff-it/ziggy" = "latest"
"github:kristoff-it/zine" = "latest"
"github:neurocyte/flow" = "latest"
"github:light-cms/md2smd" = "latest"
"github:sass/dart-sass" = "latest"
node = "24"
"npm:surge" = "latest"
superhtml = "latest"
"npm:parcel" = "latest"
bun = "latest"
"npm:pagefind" = "latest"
biome = "latest"
prettier = "latest"
# wrangler = { version = "latest", allow_builds = ["esbuild", "sharp", "workerd"] }

[settings]
experimental = true


[tasks.fetch]
run = "bun scripts/fetch.js"
description = "fetch the latest posts"

[tasks.build]
run = ["mise fetch", "zine release -f", "pagefind --site public", "bun install", "bun run build"]
description = "build the site"

[tasks.dev]
run = "zine"
description = "start the dev server"

[tasks.deploy]
run = [
    "mise run build",
    "surge public/ publish",
]
description = "deploy the site"

```

The matching GitHub Actions workflow:

```yaml
name: cloudflare pages

on:
  push:
    branches:
      - main
  workflow_dispatch:
  repository_dispatch:
    types: [content_update, blog_update]

permissions:
  contents: read
  pages: write
  id-token: write

jobs:
  deploy:
    runs-on: ubuntu-latest
    container:
      image: ghcr.io/jdx/mise:debian
    steps:
      - name: checkout code
        uses: actions/checkout@main
      - name: cache mise dependencies
        uses: actions/cache@main
        with:
          path: |
            /root/.local/share/mise/installs
            /root/.local/share/mise/cache
          key: mise-{% raw %}${{ runner.os }}{% endraw %}
          restore-keys: |
            mise-{% raw %}${{ runner.os }}{% endraw %}
      - name: Install dependencies
        shell: bash
        run: |
            mise trust
            mise deps
            mise install
            mise run build
      - name: Deploy to surge
        shell: bash
        run: mise run deploy
        env:
          SURGE_TOKEN: {% raw %}${{ secrets.SURGE_TOKEN }}{% endraw %}
```

Generate a `SURGE_TOKEN` with `surge token` and store it as a repository secret as shown below.

![adding secrets in actions](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-1d6f7d.webp "adding secrets for actions")
