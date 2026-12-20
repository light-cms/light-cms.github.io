---
title: revisión surge.sh como una plataforma de implementación
description: >-
  CLI primera plataforma de publicación para la web. servir y administrar sitios web directamente desde su terminal con flujos de trabajo de publicación rápida, dominios personalizados y herramientas diseñadas para desarrolladores.
date: '2026-11-29T20:22:37Z'
draft: verdad
keywords: [ ]
tags:
  - oleada
  - luces
  - código abierto
  - cirge.sh
  - estático
  - sitio web
isCJKLanguage: falso
headless: falso
slug: revisión-quirúrgica-un-plataforma de despliegue
---

Ya hemos discutido sobre todos los beneficios de los generadores estáticos de sitios y cómo puede ayudarnos a crear un planeta más verde y más conectado.

introduciendo [Surge.sh](http://surge.sh) El CDN global para sus sitios estáticos.

Para ser honesto los 14 15 CDN de cirugía en todo el mundo hacen que su sitio se sienta igual de rápido y suave para todos los usuarios.



![nulo](https://i.ibb.co/4ZWXSJ8r/image-png.png)

el plan libre del cirujano viene sin cadenas adjuntas, incluso para cosas comerciales y son generosos con la parte de alojamiento su plan pro es como un botón de donación disfrazado.

![nulo](https://i.ibb.co/RpRsbStc/image-png.png)

Pero la puntuación de autoridad de un sitio que utiliza el subdominio de cirge generalmente está despriorizada con subdominios `.surge.sh`.

Si ya había elegido su generador estático de sitios después de debates y discusión. Todo puede ser desplegado al salir de cualquiera de ellos simplemente asegúrese de que su sitio contiene un archivo `CNAME` Con el dominio como para nosotros es `blogs. ightcms.me`

Si crea un sitio de portafolio puede que le guste tener `example.com`  —-&gt; su sitio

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



> [~~f4bdb05de2d85f25.surge.sh~~](http://f4bdb05de2d85f25.surge.sh) —&gt; cambiar a su dominio por ej. www.example.com



y cambiar el archivo de configuración
