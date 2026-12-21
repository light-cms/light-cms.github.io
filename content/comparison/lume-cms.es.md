---
title: 'Lume: Un generador de sitios estáticos para Deno'
description: >-
  Una visión general de Lume, un generador estático de sitios para Deno: formatos de contenido, opciones de plantilla, plugins, y cuando se ajusta a su proyecto.
date: '2026-10-14T15:40:00Z'
draft: falso
tags:
  - ssg
  - lume
  - deno
  - sitios estáticos
slug: lume-cms
---

[Lume](https://lume.land/) Es un generador estático de sitios construido para el ecosistema Deno. Genera HTML estático a partir de archivos de contenido, plantillas y datos, haciéndolo adecuado para blogs documentación, y otros sitios de contenido que pueden ser desplegados en un CDN.

![nulo](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-255bd6.webp)

## Qué proporciona [Lume](https://lume.land/)


| Área                  | Qué esperar                                                           | operar                                                     |
|:--------------------- |:--------------------------------------------------------------------- |:---------------------------------------------------------- |
| Tiempo de ejecución   | Ejecuta en Deno                                                       | ecosistema más pequeño que los generadores basados en Node |
| Formatos de contenido | Markdown, archivos de datos, plantillas; los plugins amplían formatos | Plugin/opciones de configuración añaden complejidad        |
| Plantilla             | Soporta múltiples motores de plantillas y JSX a través de plugins     | El equipo necesita elegir las convenciones temprano        |
| Salida                | Archivos estáticos para CDN/hosting estático                          | Características dinámicas requieren servicios separados    |


## Cuando [de](https://lume.land/) es un buen ajuste

[Lume](https://lume.land/) es una elección razonable si su equipo ya utiliza Deno y quiere un generador estático de sitios con plantillas flexibles y un canalizador de plugins. Es menos convincente si su equipo depende del ecosistema Node/npm, los flujos de trabajo existentes/Hugo/Astro o un gran mercado temático.

## [Edición de](https://lume.land/) y contenido

[Lume](https://lume.land/) gestiona la generación del sitio, no la edición de contenido. Si los escritores necesitan una interfaz en un navegador, empareje [Lume](https://lume.land/) con un CMS basado en Git que commits Markdown o archivos de contenido compatibles al repositorio.

Para comparaciones más amplias de SSG, consulte [Mejores Generadores Estáticos de Sitio en 2026](/blog/best-static-site-generators/) y [Veinte contra Astro](/blog/eleventy-vs-astro/).
