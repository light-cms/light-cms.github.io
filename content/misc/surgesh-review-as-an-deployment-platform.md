---
title: Surge.sh review as a deployment platform
description: >-
  CLI first publishing platform for serving and managing websites directly from
  your terminal, with fast publishing workflows, custom domains, and developer
  focused tools.
date: "2026-11-29T20:22:37Z"
draft: false
taxonomies:
  tags:
    - surge
    - lightcms
    - opensource
    - surge.sh
    - static
    - website
isCJKLanguage: false
headless: false
---

We have already discussed all the benefits of static site generators and how can static site help us creating a greener planet and more connected one.

introducing [Surge.sh](http://surge.sh) The global CDN for your static sites.

To be honest surge’s 14 15 CDN all over the world makes your site feel equally fast and smooth to all the users.

![surge.sh](https://i.ibb.co/4ZWXSJ8r/image-png.png "surge.sh")

Surge’s free plan comes with no strings attached, even for commercial stuff and they are generous with the hosting part their pro plan is like a donation button in disguise.

![pricing](https://i.ibb.co/RpRsbStc/image-png.png "pricing")

But the authority score of a site using surge’s subdomain is generally deprioritized with `.surge.sh` subdomains.

If you had already chosen your static site generator after debates and discussion. All can be deployed on surge from any of them just make sure your site contains a file `CNAME` With the domain like for us it’s `blogs.lightcms.me`

If making a portfolio site you may love to have `example.com` —-&gt; your site

But transferring an apex domain like

| subdomain | type of record | result                                                                   |
| --------- | -------------- | ------------------------------------------------------------------------ |
| @         | CNAME          | Delegating the apex domain to a CNAME record is not recommended.         |
| www       | cname          | You can delegate the www subdomain to a service by using a CNAME record. |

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

create a file `CNAME` preferably with the static directory

> [~~f4bdb05de2d85f25.surge.sh~~](http://f4bdb05de2d85f25.surge.sh) —&gt; change to your domain i.e. [www.example.com](http://www.example.com)

And change the configuration file of the ssg to reflect something like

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

that’s it

```bash
makko . && surge publish ./web/        
```

here `./web` can be dist. If automating the entire process with [MISE](https://mise.jdx.dev/) Then this will be predictable, reproducible, auditable at each and every step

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

Don’t worry surge follows a deferred way of deployment.

sample `mise.toml`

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

ci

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

Generate the `SURGE_TOKEN` using the `surge token` Command and store it as shown below.

![adding secrets in actions](https://i.ibb.co/LXFkPdWY/2026-11-25-01-46-21-p-m-Github-Demo.gif "adding secrets for actions")
