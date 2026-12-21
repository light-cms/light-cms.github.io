---
title: "¿Qué es un CMS basado en Git?"
description: "Un CMS basado en Git almacena contenido como archivos en un repositorio Git y convierte las acciones del editor en commits."
date: "2026-10-16T10:50:00.000Z"
draft: falso
tags:
  - git
  - cms
  - sitios estáticos
  - markdown
slug: git-based-cms-explained
---

Un CMS basado en Git almacena contenido como archivos en un repositorio Git en lugar de filas en una base de datos. Los autores editan contenido en una interfaz visual, y el CMS guarda esos cambios como Git confirma. Un generador estático de sitios o construir pipeline entonces lee los archivos y produce el sitio.

## Cómo funciona una arquitectura CMS basada en Git

En un CMS tradicional, el contenido habitualmente vive en una base de datos y la aplicación procesa páginas en el momento de cada solicitud. En un CMS basado en Git, la creación está separada de la entrega.

```text
Writer -> Visual editor -> Git commit (Markdown + front matter)
                                │
                                ▼
                        Git repository
                                │
                                ▼
                   CI/CD build (Astro, Hugo, Zola, etc.)
                                │
                                ▼
                  Static files -> CDN -> Reader
```

| Componente         | Rol en un CMS basado en Git                                           |
|:------------------ |:--------------------------------------------------------------------- |
| Repositorio Git    | Almacena archivos de contenido, historial y metadatos de colaboración |
| Editor CMS         | Proporciona una interfaz de escritura y crea commits o pull requests  |
| Construir pipeline | Convierte los archivos de origen en salida estática desplegable       |
| CDN/host           | Se construyen archivos para los lectores                              |

## ¿Qué sucede cuando se publica

Publicar en un CMS basado en Git normalmente escribe un archivo Markdown con materia frontal y lo envía al repositorio.

```markdown
---
title: "Envía el nuevo panel"
date: 2026-10-16T09:00:00Z
delett: false
tags:
  - product
---

Nuestro panel de control rediseñado ahora está disponible para todos los usuarios.
```

Ese commit puede proporcionar persistencia de contenido, un rastro de auditoría, copia de seguridad remota a través de su host Git, y un disparador de despliegue para CI/CD. El comportamiento exacto depende del CMS y del flujo de trabajo del repositorio.

## Beneficios de almacenar contenido en Git

Git da características de flujos de trabajo de contenido que los CMS de base de datos a menudo implementan por separado:

- Historial de revisión: Los gráficos muestran lo que cambió en un archivo, quién lo cambió y cuándo.
- Rollback: Puede revertir un commit específico o restaurar un archivo sin anular contenido no relacionado.
- Revisar los flujos de trabajo: Las ramas y pull requests pueden apoyar la revisión editorial antes de publicar.
- Portabilidad: Los archivos Markdown pueden moverse entre los generadores estáticos de sitios y los proveedores de alojamiento con menos pasos de migración que las exportaciones de bases de datos propietarias.

## Ofertas y limitaciones

El CMS basado en Git es un buen ajuste para los blogs, la documentación y sitios de marketing. No son aptos para todos los productos.

- **No runtime content queries:** Static builds do not provide database queries for each request by default. El contenido adaptado a cada usuario o contenido altamente relacional normalmente necesita un backend de la aplicación o un CMS respaldado por una base de datos.
- **Build latency:** Publishing requires a build and deploy step. Para muchos sitios esto es aceptable, pero es más lento que editar un registro de base de datos en vivo.
- **Merge conflicts:** Two people editing the same file can create conflicts. El archivo por flujos de trabajo de mensajes reduce el riesgo.
- **Permission granularity:** Git permissions usually apply to repositories or branches, not individual fields.

Mi opinión es que la gestión de contenido basada en Git es la mejor opción por defecto para los sitios editoriales donde el contenido debe ser portable, revisable, y desplegable como archivos estáticos. El contraargumento son los equipos operativos que necesitan colaboración en vivo, permisos complejos o datos dinámicos pueden pasar más tiempo trabajando alrededor de Git que beneficiándose de ello.

## Qué evaluar en un CMS basado en Git

1. **Editor quality**: Check whether writers can edit comfortably without touching raw Git commands.
2. **Front matter handling:** Confirm the CMS preserves your existing fields and formats.
3. **Publishing model:** Decide whether you need direct commits, pull requests, or draft branches.
4. **Lock in risk**: Make sure your content remains usable as plain files if you stop using the CMS.

For product comparisons, see [Top Git based CMS Platforms](/comparison/top-git-cms) and [Git based vs. Traditional Headless CMS](/blog/headless-vs-git-based-cms/).
