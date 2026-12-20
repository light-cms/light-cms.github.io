---
title: Revue Surge.sh en tant que plateforme de déploiement
description: >-
  CLI première plateforme de publication pour la gestion et la gestion des sites Web directement à partir de votre terminal, avec des flux de travail à publication rapide, des domaines personnalisés et des outils axés sur les développeurs.
date: "2026-11-29T20:22:37Z"
draft: Faux
tags:
  - poussée
  - lightcms
  - Source opensource
  - chirurgien.sh
  - statique
  - site web
isCJKLanguage: Faux
headless: Faux
slug: surgesh-review
---

Nous avons déjà discuté de tous les avantages des générateurs de sites statiques et comment les sites statiques peuvent nous aider à créer une planète plus verte et plus connectée.

introducing [Surge.sh](http://surge.sh) The global CDN for your static sites.

Pour être honnête avec 14 15 serveurs partout dans le monde, votre site se sent aussi rapide et lisse pour tous les utilisateurs.

![null](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-43a381.webp)

Le plan gratuit de Surge’s est fourni sans cordes, Même pour les choses commerciales et ils sont généreux avec la partie d'hébergement leur plan pro est comme un bouton de don déguisé.

![null](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-400cc4.webp)

Mais le score d'autorité d'un site en utilisant le sous-domaine du chirurgien est généralement dépriorisé avec les sous-domaines `.surge.sh`.

Si vous aviez déjà choisi votre générateur de site statique après débats et discussions. Tous peuvent être déployés en poussant de n'importe lequel d'entre eux, assurez-vous simplement que votre site contient un fichier `CNAME` Avec le domaine comme pour nous c'est `blogs. ightcms.me`

Si vous créez un site de portefeuille, vous pouvez aimer avoir `example.com` —-&gt; votre site

Mais le transfert d'un domaine apex comme

| sous-domaine | type d'enregistrement | résultat                                                                                    |
| ------------ | --------------------- | ------------------------------------------------------------------------------------------- |
| @            | NOM                   | Déléguer le domaine apex à un enregistrement CNAME n'est pas recommandé.                    |
| www          | cname                 | Vous pouvez déléguer le sous-domaine www à un service en utilisant un enregistrement CNAME. |

Si vous préférez toujours cette approche, vous pouvez utiliser une solution de contournement en redirigeant le domaine apex (example.com) vers [www.example.com](http://www.example.com).

```bash
.
── blog
── CNAME
── makko.md
文<unk> ─ styles. ss
── makko.json
── templates
── feed.html
文<unk> ─ post. tml
<unk> ── Web
    ── CNAME
    ── feed. tom
    ── feed.json
    ── feed. ss
    ── index.html
    ── makko. tml
    ─ makko.md
    <unk> ─ styles.css
```

créer un fichier `CNAME` de préférence avec le répertoire statique

> [~~f4bdb05de2d85f25.surge.sh~~](http://f4bdb05de2d85f25.surge.sh) —&gt; changer de domaine par exemple [www.example.com](http://www.example.com)

Et changez le fichier de configuration du ssg pour qu'il reflète quelque chose comme

```json
{
    "$schema": "https://makko.starlightnet.work/schema. fils,
    "title": "My Makko blog!",
    "description": "Mon propre blog fait avec Makko! ,
    "url": "https://f4bdb05de2d85f25. urge. h",
    "paths": {
        "symlinks_enabled": false,
        "cleanup_mode": "none",
        "source": "blog/",
        "modèles": "modèles/",
        "output": "web/"
    },
    "feeds": {
        "html": "index. tml",
        "atom": "feed.atom",
        "rss": "feed. ss",
        "json": "feed. fils"
    },
    "custom": {
        "hey1": "Vous pouvez ajouter n'importe quoi ici, puis référencez-le dans vos modèles",
        "hey2": "ou les fichiers markdown comme ceci: {% raw %}{{custom.hey1}}, {{custom.hey2}}{% endraw %}",
        "note": "Toute entrée JSON via STDIN sera superposée au-dessus de cette."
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

```

Assurez-vous de mettre à jour l'URL pour qu'elle corresponde à la configuration de votre SSG (générateur de site statique).

c'est ça

```bash
makko . && publication./web/
```

ici `./web` peut être dist. Si vous automatisez l'ensemble du processus avec [MISE](https://mise.jdx.dev/) alors ce sera prévisible, reproductible, auditable à chaque étape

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

   Success! - Publié sur f4bdb05de2d85f25.surge.sh


```

Soit dit en passant, si vous souhaitez utiliser un domaine personnalisé comme `blogs.example.com`

mettre un enregistrement `CNAME` de

```bash

     CNAME geo.surge.world
     A (apex) 138.197.235.123


```

Ne vous inquiétez pas, la poussée suit un mode de déploiement différé.

échantillon `mise.toml`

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

Générez la commande`SURGE_TOKEN` en utilisant le jeton de surcharge `` et stockez-le comme montré ci-dessous.

![ajout de secrets dans les actions](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-1d6f7d.webp "ajout de secrets pour les actions")
