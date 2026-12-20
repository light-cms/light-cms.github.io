---
title: Revisión de Surge.sh como plataforma de despliegue
description: >-
  CLI primera plataforma de publicación para servir y administrar sitios web directamente desde su terminal, con flujos de trabajo de publicación rápida, dominios personalizados y herramientas enfocadas al desarrollador.
date: "2026-11-29T20:22:37Z"
draft: falso
tags:
  - oleada
  - luces
  - código abierto
  - cirge.sh
  - estático
  - sitio web
isCJKLanguage: falso
headless: falso
slug: surgesh-review
---

Ya hemos discutido sobre todos los beneficios de los generadores estáticos de sitios y cómo puede ayudarnos a crear un planeta más verde y más conectado.

introduciendo [Surge.sh](http://surge.sh) El CDN global para sus sitios estáticos.

Para ser honesto los 14 15 servidores de cirugía en todo el mundo hacen que su sitio se sienta igual de rápido y suave para todos los usuarios.

![nulo](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-43a381.webp)

El plan gratuito de cirge viene sin cadenas adjuntas, incluso para cosas comerciales y son generosos con la parte de alojamiento su plan pro es como un botón de donación disfrazado.

![nulo](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-400cc4.webp)

Pero la puntuación de autoridad de un sitio que utiliza el subdominio de cirge generalmente está despriorizada con subdominios `.surge.sh`.

Si ya había elegido su generador estático de sitios después de debates y discusión. Todo puede ser desplegado al salir de cualquiera de ellos simplemente asegúrese de que su sitio contiene un archivo `CNAME` Con el dominio como para nosotros es `blogs. ightcms.me`

Si crea un sitio de portafolio puede que le guste tener `example.com` —-&gt; su sitio

Pero transfiriendo un dominio apex como

| subdominio | tipo de registro | resultado                                                               |
| ---------- | ---------------- | ----------------------------------------------------------------------- |
| @          | NOMBRE           | Delegar el dominio apex a un registro CNAME no es recomendable.         |
| Bueno      | nombre           | Puede delegar el subdominio www a un servicio usando un registro CNAME. |

Si todavía prefiere este enfoque, puede utilizar una solución alternativa redirigiendo el dominio apex (ejemplo.com) a [www.example.com](http://www.example.com).

```bash
.
★ blog
Ninguno: CNAME
mañano.md
Estilos aplanados. ★
► makko.json
Ningunidades de plantillas
téminos, feed.html
Ningunamente, post. tml
tml
    → web 
 → CNAME
    → feed. tom
    ► feed.json
    → feed. ★
    ► index.html
    → ✓ makko. tml
    tml
    tml 
 tml styles.c(debate)
```

crear un archivo `CNAME` preferiblemente con el directorio estático

> [~~f4bdb05de2d85f25.surge.sh~~](http://f4bdb05de2d85f25.surge.sh) —&gt; cambiar a su dominio. [www.example.com](http://www.example.com)

Y cambie el archivo de configuración del ssg para reflejar algo como

```json
{
    "$schema": "https://makko.starlightnet.work/schema. son",
    "title": "Mi Makko blog!",
    "description": "Mi propio blog hecho con Makko! ,
    "url": "https://f4bdb05de2d85f25. instar. h",
    "paths": {
        "symlinks_enabled": false,
        "cleanup_mode": "None ",
        "source": "blog/",
        "templates": "templates/",
        "salida": "web/"
    },
    "feeds": {
        "html": "index. tml",
        "atom": "feed.atom",
        "rs": "feed. ss",
        "json": "feed. hijo"
    },
    "custom": {
        "hey1": "Puedes añadir cualquier cosa aquí, luego referenciarlo en sus plantillas",
        "hey2": "o archivos markdown como este: {% raw %}{{custom.hey1}}, {{custom.hey2}}{% endraw %}",
        "nota": "Cualquier entrada JSON a través de STDIN será superpuesta por encima de esto".
    },
    "callbacks": {
        "on_change": null,
        "on_create": null,
        "on_delete": null,
        "on_modify":
    nulo,
    "hashes": {
        "meet-makko0": "rR80H5YlF1w"
    }
}
```

Asegúrese de actualizar la URL para que coincida con la configuración de su SSG designado (generador de sitios estáticos).

eso es

```bash
makko . && publicar sobrecarga./web/
```

aquí `./web` puede ser dist. Si automatiza todo el proceso con [MISE](https://mise.jdx.dev/) entonces esto será predecible, reproducible, audaz en cada paso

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

   Success! - Publicado en f4bdb05de2d85f25.cirge.sh


```

Por cierto, si quieres usar un dominio personalizado como `blogs.example.com`

poner un registro `CNAME` de

```bash

     CNAME geo.surge.world
     A (apex) 138.197.235.123


```

No se preocupe, sigue una forma diferida de despliegue.

muestra `mise.toml`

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
nombre: páginas de cloudflare

on:
  push:
    branches:
      - main
  workflow_dispatch:
  repository_dispatch:
    types: [content_update, blog_update]

permisos:
  contents: read
  pages: write
  id-token: write

jobs:
  deploy:
    runs-on: ubuntu-latest
    container:
      image: ghcr. o/jdx/mise:debian
    steps:
      - name: checkout code
        uses: actions/checkout@main
      - name: cache mise dependencies
        uses: actions/cache@main
        with:
          path: |
            /root/. ocal/share/mise/installs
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
            mise run build
      - name: Deploy to surge
        shell: bash
        run: mise run deploy
        env:
          SURGE_TOKEN: {% raw %}${{ secrets.SURGE_TOKEN }}{% endraw %}
```

Genera el comando`SURGE_TOKEN` usando el comando `Sound token` y guárdelo como se muestra a continuación.

![añadir secretos en las acciones](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-1d6f7d.webp "añadir secretos para acciones")
