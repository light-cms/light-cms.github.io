---
title: Revisão do Surge.sh como uma plataforma de implantação
description: >-
  Primeira plataforma de publicação CLI para servir e gerenciar sites diretamente a partir do seu terminal, com fluxos de trabalho rápidos de publicação, domínios personalizados e ferramentas focadas em desenvolvedores.
date: "2026-11-29T20:22:37Z"
draft: Falso
tags:
  - aumento
  - luzes
  - código-aberto
  - cirurgião.sh
  - estático
  - Site
isCJKLanguage: Falso
headless: Falso
slug: surgesh-review
---

Nós já discutimos todos os benefícios dos geradores de site estáticos e como o site estático pode nos ajudar a criar um planeta mais verde e mais conectado.

introduzindo [Surge.sh](http://surge.sh) O CDN global para seus sites estáticos.

Ser um cirurgião honesto de 14 servidores em todo o mundo faz com que seu site se sinta igualmente rápido e suave para todos os usuários.

![nulo](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-43a381.webp)

O plano gratuito do cirurgia vem sem sequências de caracteres anexadas, Mesmo para coisas comerciais e para elas são generosas com a parte que organizam o seu plano profissional é como um botão de doação disfarçada.

![nulo](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-400cc4.webp)

Mas a pontuação de autoridade de um site usando o subdomínio do circo é geralmente despriorizada com os subdomínios `.surge.sh`.

Se você já escolheu o seu gerador de site estático após debates e discussões. Todos podem ser implantados com um surto a partir de qualquer um deles, basta verificar se o seu site contém um arquivo `CNAME` Com o domínio como para nós é `blogs. ightcs.me`

Se fizer um site de portfólio você pode adorar ter `example.com` —-&gt; seu site

Mas transferir uma forma de domínio apex

| subdomínio | tipo de registro | resultado                                                                |
| ---------- | ---------------- | ------------------------------------------------------------------------ |
| @          | CNAME            | Delegar domínio apex a um registro CNAME não é recomendado.              |
| WWW        | cname            | Você pode delegar o subdomínio www a um serviço usando um registro CNME. |

Se você ainda preferir essa abordagem, você pode usar uma solução alternativa, redirecionando o domínio apex (exemplo.com) para [www.example.com](http://www.example.com).

```bash
.
── blog
├── CNAME
├─── makko.md
── styles. ss
─── makko.json
── modelos
─── feed.html
── post. tml
── web
    ── CNAME
    ── feed feed . tom
    ── feed.json
    ── feed feeded. ss
    ── index.html
    ── makko. tml
    ── makko.md
    ── styles.css
```

criar um arquivo `CNAME` de preferência com o diretório estático

> [~f4bdb05de2d85f25.surge.sh~~](http://f4bdb05de2d85f25.surge.sh) —&gt; muda o seu domínio, ou seja, [www.example.com](http://www.example.com)

E altere o arquivo de configuração do ssg para refletir algo como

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

Certifique-se de atualizar a URL para corresponder à configuração do SSG designado (gerador do site estático).

que é

```bash
makko . && surge publicar ./web/
```

aqui `./web` pode ser um disco. Se automatizar todo o processo com [MISE](https://mise.jdx.dev/) Em seguida, isso será previsível, reprodutível, auditável em cada etapa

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

   Success! - Publicado em f4bdb05de2d85f25.surge.sh


```

A propósito, se você quiser usar um domínio personalizado como `blogs.example.com`

colocar um registro `CNAME` de

```bash

     CNAME geo.surge.world
     A (apex) 138.197.235.123


```

Não se preocupe se o aumento segue uma forma adiada de implantação.

amostra `mise.toml`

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

Gere o`SURGE_TOKEN` usando o Comando `token` e armazene-o como mostrado abaixo.

![adicionando segredos em ações](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-1d6f7d.webp "adicionando segredos para ações")
