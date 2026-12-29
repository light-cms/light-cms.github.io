---
title: '¿Qué es un Generador Estático de Sitios?'
description: >-
  Un generador estático de sitios compila Markdown y plantillas en HTML, CSS y JavaScript antes de su implementación. Aprende cómo construye trabajo, beneficios y descuentos.
date: '2026-11-16T08:58:17.908Z'
draft: falso
keywords:
  - qué es un generador de sitio estático
  - generador de sitio estático
  - ssg explicado
  - cómo funcionan los sitios estáticos
  - pre-renderizado html
tags:
  - ssg
  - luces
  - hugo
  - astro
  - jamstack
slug: generador estático-sitio
image: >-
  https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-4cbd75.webp
---

Un generador estático de sitios (SSG) compila archivos de contenido, plantillas y activos en HTML estático, CSS y JavaScript antes de su implementación. En lugar de renderizar dinámicamente cada página en cada petición, el paso de construcción produce archivos que un CDN o un servidor web pueden entregar directamente.

## Cómo funciona un generador de sitio estático

```text
Content (Markdown + front matter)
Templates and components
Assets and configuration
        │
        ▼
    SSG build
        │
        ▼
 public/ or dist/
        │
        ▼
 CDN / static host
```

Un generador de sitio estático típico hace algunas cosas:

1. **Contenido de lectura:** Analiza los metadatos de Markdown y frontmatter como título, fecha, etiquetas y estado de borrador.
2. **Aplica plantillas:** Mapa el contenido de los diseños de páginas, listas, taxonomías y feeds.
3. **Genera salida:** Escribe páginas HTML, canales RSS, mapas del sitio e índices de búsqueda.
4. **Copia los activos:** Mueve imágenes, fuentes y archivos estáticos al directorio de salida.

## Beneficios y descuentos


| Beneficio                           | Por qué importa                                                     | Apagar                                                               |
|:----------------------------------- |:------------------------------------------------------------------- |:-------------------------------------------------------------------- |
| Entrega rápida                      | Los archivos precompilados pueden ser servidos desde una caché CDN  | Se requiere un paso de construcción después de cada cambio           |
| Superficie de ejecución más pequeña | No se necesita tiempo de ejecución o base de datos para las páginas | Características dinámicas necesitan API o JavaScript en el navegador |
| Portabilidad                        | El contenido a menudo vive como archivos Markdown simples           | Los ecosistemas de plantillas y plugins varían según el generador    |


Los generadores estáticos de sitios funcionan bien para blogs, documentación y sitios de portafolio. Son menos adecuados cuando cada petición necesita un procesamiento personalizado en el servidor o consultas de bases de datos en vivo.

## Generadores comunes de sitios estáticos

Los SSGs populares incluyen Astro, Hugo, Zola, Pacífico, Jekyll y SvelteKit en modo estático. Para una comparación, consulte [los mejores generadores estáticos de sitios en 2027](/blog/best-static-site-generators/).

![generador de sitio estático](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-4cbd75.webp)

## Donde cabe un CMS basado en git

Un SSG maneja el renderizado, y un CMS basado en git maneja la creación dando a los editores una interfaz del navegador que compromete Markdown en el repositorio. Esto mantiene la entrega estática al mismo tiempo que hace que la edición de contenido sea accesible a las personas que no son desarrolladores. Ver [¿Qué es LightCMS?](/blog/what-is-lightcms/) para un ejemplo.

[Aprende cómo construir una web verde, con generadores estáticos de sitios.](https://blogs.lightcms.me/blog/greener-web-static-sites/)
