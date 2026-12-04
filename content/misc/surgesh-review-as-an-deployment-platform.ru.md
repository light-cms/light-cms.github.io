---
title: рассмотрение surge.sh в качестве платформы для развертывания
description: >-
  CLI первая платформа для публикации в Интернете. обслуживать и управлять веб-сайтами прямо из вашего терминала с быстрыми процессами публикации, пользовательскими доменами и инструментами для разработчиков.
date: '2026-11-29T20:22:37Z'
draft: ложь
tags:
  - всплеск
  - молнии
  - прозрачный
  - хирург
  - статический
  - сайт
isCJKLanguage: ложь
headless: ложь
slug: surgesh-review-as-an-deployment ment-platform
---

Мы уже обсудили все преимущества статических генераторов сайтов и то, как статический сайт поможет нам создать более зеленую планету и более подключенную к нему.

внедрение [Surge.sh](http://surge.sh) глобального CDN для ваших статических сайтов.

Для того, чтобы быть честным хирургом, 14 15 CDN по всему миру делает ваш сайт столь же быстрым и гладким для всех пользователей.



![пустой](https://i.ibb.co/4ZWXSJ8r/image-png.png)

бесплатный план хирурга не привязан ни к одной строке, даже для коммерческих вещей, и они щедро с хостингом часть их Pro план, как кнопка пожертвования в маскировке.

![ценообразование](https://i.ibb.co/RpRsbStc/image-png.png)

Но рейтинг авторитета сайта, использующего поддомены хирурга, как правило, деприоритизируется с субдоменами `.surge.sh`.

Если вы уже выбрали ваш статический генератор сайта после дебатов и обсуждений. Все они могут быть развернуты на всплеске с любого из них, просто убедитесь, что ваш сайт содержит файл `CNAME` с таким доменом, как для нас, это `блог. ightcms.me`

Если сделать сайт портфолио, вы можете любить иметь `example.com`  - -&gt; ваш сайт

Но передача apex домена как


| поддомен | тип записи | результат                                                           |
| -------- | ---------- | ------------------------------------------------------------------- |
| @        | ЧПУ        | Делегирование высшего домена записи CNAME не рекомендуется.         |
| www      | имя        | Вы можете делегировать www поддомен сервису с помощью записи CNAME. |


Если вы по-прежнему предпочитаете этот подход, вы можете использовать обход, перенаправив apex домен (example.com) на [www.example.com](http://www.example.com).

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



создать файл `CNAME` предпочтительно со статическим каталогом



> [~~f4bdb05de2d85f25.surge.sh~~](http://f4bdb05de2d85f25.surge.sh) —&gt; изменение на ваш домен ie. [www.example.com](http://www.example.com)



и измените конфигурационный файл ssg, чтобы он отражал что-то вроде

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
    "хэш": {
        "meet-makko0": "rR80H5YlF1w"
    }
}
```

Обязательно измените URL на конфигурацию ssg.



это

```bash
makko . && прирост опубликовать./web/        
```

Здесь `./web` может быть отключен. Если не удается автоматизировать весь процесс, то это будет предсказуемым, воспроизводимым, поддающимся проверке на каждом шаге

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

   Success! - Опубликовано в f4bdb05de2d85f25.surge.sh


```

кстати, если хотите это в пользовательском домене, например [blog.example.com](http://blog.example.com)

поместить имя записи

```bash

     CNAME geo.surge.world
     A (apex) 138.197.235.123


```

Не волнуйтесь за отсрочкой развертывания.

пример `mise.toml`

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
имя: cloudflare страницы

on:
  push:
    ветвей:
      - основная
  workflow_dispatch:
  repository_dispatch:
    типы: [content_update, blog_update]

разрешения:
  содержимое: чтение
  страниц: написать
  id-token: write

jobs:
  deployment :
    runs-on: ubuntu-latest
    container:
      image: ghcr. o/jdx/mise:debian
    шагов:
      - имя: код оформления
        использований: actions/checkout@main
      - имя: имя кэша mise dependencies
        использований: actions/cache@main
        с:
          путь: |
            /root/. ocal/share/mise/installs
            /root/. ocal/share/mise/cache
          ключ: mise-{% raw %}${{ runner.os }}{% endraw %}
          ключи восстановления: |
            mise-{% raw %}${{ runner.os }}{% endraw %}
      - имя: установочные зависимости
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
          SURGE_TOKEN: {% raw %}${{ secrets.SURGE_TOKEN }}{{ secrets.SURGE_TOKEN }}{% endraw %} {% endraw %} {% endraw %}
```

создать `SURGE_TOKEN` через

`surge token` command

и храните понравившиеся

![секретные действия](https://i.ibb.co/LXFkPdWY/2026-11-25-01-46-21-p-m-Github-Demo.gif)
