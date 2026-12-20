---
title: 作为部署平台的Surge.sh 审查
description: >-
  CLI 首次发布平台，直接从您的终端服务和管理网站，快速发布工作流、自定义域名和开发者专用工具。
date: "2026-11-29T20：22：37Z"
draft: false
tags:
  - 增量
  - 闪光
  - 打开源
  - 外科医生.sh
  - 静态的
  - 网站
isCJKLanguage: false
headless: false
slug: surgesh-review
---

我们已经讨论了静态站点发电机的所有好处，以及静态站点如何能够帮助我们建立一个更加绿色和更加连接的地球。

为您的静态站点介绍了 [Surge.sh](http://surge.sh) 全局CDN。

为了诚实的外科医生，全世界共有1415台服务器，使您的网站对所有用户都同样快速和顺畅。

![空的](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-43a381.webp)

剩余的免费计划没有附加字符串， 甚至对于商业用品，他们对托管部分慷慨解囊，他们的Pro Plan 就像一个捐赠按钮来伪装。

![空的](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-400cc4.webp)

但是一个使用外科员子域的网站的权威分数通常与 `.surge.sh` 子域名放开优先级。

如果您已经在辩论和讨论后选择了静态站点生成器。所有都可以从其中任何一个站点快速部署，只需确保您的站点包含一个文件 `CNAME` 与我们相同的域名是 `博客。 ightcms.me`

If making a portfolio site you may love to have `example.com` —-&gt; your site

但转让一个顶级域名

| 子域  | 记录类型  | 结果                          |
| --- | ----- | --------------------------- |
| @   | CNAME | 不建议将顶级域委托给一个 CNAME 记录。      |
| www | 名称    | 您可以使用CNAME记录将www 子域委托给一个服务。 |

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

创建一个文件 `CNAME` 最好与静态目录

> [~~f4bdb05de2d85f25.surge.sh~~](http://f4bdb05de2d85f25.surge.sh) —&gt; 更改为您的域，即 [www.example.com](http://www.example.com)

然后更改ssg的配置文件以反映类似的内容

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
    "callbacks": w
        "on_change": null,
        "on_create": null,
        "on_delete": null,
        "on_modify": null
    },
    "hashes": Power
        "meet-makko0": "rR80H5YlF1w"
    }
}
```

请确保您更新URL以匹配您指定的 SSG 配置(静态站点生成器)。

这是这样的

```bash
makko . && 快速发布./web/
```

这里的 `./web` 可以是不可用的。如果将整个过程自动为 [MISE](https://mise.jdx.dev/) 然后这将是可预测的、可复制的、每一步都可审计的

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

   Success! - 发布到 f4bdb05de2d85f25.surge.sh


```

顺便说一句，如果您想要使用自定义域名，如 `博客。示例.com`

放出一个 `CNAME` 记录

```bash

     CNAME geo.surge.world
     A (apex) 138.197.235.123


```

不要担心在部署时出现快速部署的情况。

示例 `mise.toml`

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

使用 `快速部署令牌` 生成`SURGE_TOKEN` 并将其存储在下面显示的命令。

![在动作中添加密钥](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-1d6f7d.webp "为操作添加密钥")
