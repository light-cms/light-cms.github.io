---
title: Surge.sh überprüft als Bereitstellungsplattform
description: >-
  CLI erste Publishing-Plattform für die Verwaltung und Verwaltung von Websites direkt von Ihrem Terminal, mit schnellen Publishing-Workflows, kundenspezifischen Domains und Entwickler-fokussierten Tools.
date: "2026-11-29T20:22:37Z"
draft: falsch
tags:
  - anheben
  - hellcms
  - opensquelle
  - chirurg.sh
  - statisch
  - webseite
isCJKLanguage: falsch
headless: falsch
slug: surgesh-review
---

Wir haben bereits alle Vorteile von statischen Standortgeneratoren diskutiert und wie kann statische Website uns helfen, einen grüneren und mehr verbundenen Planeten zu schaffen.

Einführung von [Surge.sh](http://surge.sh) Die globale CDN für Ihre statischen Seiten.

Um ehrlich zu sein, sorgen die 14 15 Server auf der ganzen Welt dafür, dass sich Ihre Website genauso schnell und glatt für alle Benutzer anfühlt.

![null](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-43a381.webp)

Der kostenlose Chirurgie-Plan ist ohne Saiten angehängt, auch für kommerzielle Sachen und sie sind großzügig mit dem Hosting-Teil ihr Pro Plan ist wie ein Spenden-Button in Verkleidung.

![null](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-400cc4.webp)

Aber die Autorität einer Website mit der Unterdomain eines Chirurgen wird im Allgemeinen mit `.surge.sh` Subdomains abgestuft.

Wenn Sie bereits Ihre statische Website Generator nach Debatten und Diskussionen ausgewählt. Alle können bei Überschuss von jedem von ihnen eingesetzt werden, nur stellen Sie sicher, dass Ihre Website eine Datei `CNAME` enthält. Mit der Domäne wie für uns ist es `blogs. ightcms.me`

Wenn Sie eine Portfolio-Seite erstellen, haben Sie vielleicht gerne `beispiel.com` —-&gt; Ihre Website

Aber die Übertragung einer Spitzendomain wie

| subdomain | Typ des Datensatzes | ergebnis                                                                                         |
| --------- | ------------------- | ------------------------------------------------------------------------------------------------ |
| @         | CNAME               | Es wird nicht empfohlen, die Spitzen-Domäne an einen CNAME-Datensatz zu delegieren.              |
| Mekka     | cname               | Sie können die www Subdomain an einen Dienst delegieren, indem Sie einen CNAME Record verwenden. |

Wenn Sie diesen Ansatz immer noch bevorzugen, können Sie eine Workaround verwenden, indem Sie die apex Domain (beispiel.com) an [www.example.com](http://www.example.com) weiterleiten.

```bash
.
<unk> 文<unk> Blog
<unk> <unk> <unk> <unk> <unk> <unk> CNAME
<unk> <unk> <unk> <unk> <unk> <unk> makko.md
<unk> <unk> <unk> <unk> <unk> Stile. ss
<unk> 本<unk> makko.json
<unk> 本<unk> Vorlagen
<unk> <unk> <unk> 本<unk> feed.html
<unk> <unk> <unk> <unk> Post. tml
<unk> 本<unk> web
    <unk> 本<unk> CNAME
    <unk> 本<unk> feed. tom
    <unk> 本<unk> feed.json
    <unk> 本<unk> feed. ss
    <unk> 本<unk> index.html
    <unk> <unk> makko. tml
    <unk> 本<unk> makko.md
    <unk> <unk> styles.css
```

erstelle eine Datei `CNAME` vorzugsweise mit dem statischen Verzeichnis

> [~~f4bdb05de2d85f25.surge.sh~~](http://f4bdb05de2d85f25.surge.sh) —&gt; auf Ihre Domain ändern, d.h. [www.example.com](http://www.example.com)

Und ändern Sie die Konfigurationsdatei des ssg um etwas ähnliches zu reflektieren

```json
{
    "$schema": "https://makko.starlightnet.work/schema. son",
    "title": "Mein Makko blog!",
    "description": "Mein eigener Blog gemacht mit Makko! ,
    "url": "https://f4bdb05de2d85f25. bitte. h",
    "paths": {
        "symlinks_enabled": false,
        "cleanup_mode": "keine",
        "source": "blog/",
        "Vorlagen": "Vorlagen/",
        "Ausgabe": "web/"
    },
    "feeds": {
        "html": "index. tml",
        "atom": "feed.atom",
        "rss": "feed. ss",
        "json": "feed. son"
    },
    "custom": {
        "hey1": "Du kannst hier alles hinzufügen dann referenzieren Sie es in Ihren Vorlagen",
        "hey2": "oder Markdown Dateien wie: {% raw %}{{custom.hey1}}, {{custom.hey2}}{% endraw %}",
        "Notiz": "Jede JSON-Eingabe durch STDIN wird darüber überlagert. "
    },
    "Callbacks": {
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

Stellen Sie sicher, dass Sie die URL auf die Konfiguration Ihres angegebenen SSG (statische Site-Generator) aktualisieren.

das ist es

```bash
makko . && Surge veröffentlichen ./web/
```

hier `./web` kann dist werden. If automating the entire process with [MISE](https://mise.jdx.dev/) Then this will be predictable, reproducible, auditable at each and every step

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

   Success! - Veröffentlicht auf f4bdb05de2d85f25.surge.sh


```

Übrigens, wenn du eine eigene Domain wie `blogs.example.com` verwenden möchtest.

einen `CNAME` Datensatz von

```bash

     CNAME geo.surge.world
     A (apex) 138.197.235.123


```

Keine Sorge Welle folgt einer aufgeschobenen Art der Einsetzung.

Beispiel `mise.toml`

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
name: cloudflare Seiten

on:
  push:
    branches:
      - main
  workflow_dispatch:
  repository_dispatch:
    types: [content_update, blog_update]

Berechtigungen:
  contents: read
  pages: write
  id-token: write

jobs:
  deploy:
    runs-on: ubuntu-latest
    container:
      image: ghcr. o/jdx/mise:debian
    Schritte:
      - Name: checkout code
        uses: actions/checkout@main
      - name: cache mise dependencies
        uses: actions/cache@main
        mit:
          path: |
            /root/. ocal/share/mise/installiert
            /root/. ocal/share/mise/cache
          key: mise-{% raw %}${{ runner.os }}{% endraw %}
          restore-keys: |
            mise-{% raw %}${{ runner.os }}{% endraw %}
      - name: Install dependencies
        shell: bash
        run: |
            mise trust
            mise deps
            mise install
            mise install
      - name: Deploy to surge
        shell: bash
        run: mise run deploy
        env:
          SURGE_TOKEN: {% raw %}${{ secrets.SURGE_TOKEN }}{% endraw %} $ {{ secrets.SURGE_TOKEN }} {% endraw %} $ {{ runner.os }} {% endraw %} $ {{ runner.os }} {% endraw %} {% endraw %} 
 Wiederherstellungsschlüssel: | 
 Wiederherstellungsschlüssel:
```

Generieren Sie den`SURGE_TOKEN` mit dem `Surge Token` Befehl und speichern Sie ihn wie unten dargestellt.

![Geheimnisse in Aktionen hinzufügen](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-1d6f7d.webp "füge Geheimnisse für Aktionen hinzu")
