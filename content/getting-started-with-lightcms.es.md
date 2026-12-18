---
title: Comenzando con LightCMS
description: >-
  Aprenda cómo comenzar con LightCMS, conectar su cuenta de GitHub y comenzar a escribir con un generador de sitio estático.
date: "2026-11-22T11:47:03Z"
taxonomies:
  tags:
    - luces
    - git
    - github
    - sitios estáticos
draft: falso
---

[LightCMS](https://lightcms.me) Es un sistema de gestión de contenido basado en git (cms) para sitios estáticos.

Edite los archivos Markdown con el esquema de materia frontal directamente en su navegador, luego confirme los cambios a GitHub. Su pipeline de construcción y despliegue existente se encargará automáticamente del resto.

### Antes de empezar

Lo que necesitas para empezar:

- A GitHub account.
- Un pipeline estático de implementación del sitio como Acciones de GitHub, Páginas de Cloudflare, Netlify, o Vercel.
- Lightcms bot instalado en el repositorio del sitio estático.

### Configurar pasos

1. Inicia sesión con un proveedor compatible con LightCMS.
2. Otorgue acceso [LightCMS](https://lightcms.me) al repositorio que contiene el contenido de su sitio.
3. Elige dónde viven tus mensajes, páginas y activos.
4. Cree o edite un post, incluyendo la materia principal que su generador de sitio necesita.
5. Publique el cambio, luego compruebe que su pipeline de CI/CD construya y despliegue el sitio.

## Qué verificar después de la configuración

| Comprobar                  | Resultado esperado                                              |
|:-------------------------- |:--------------------------------------------------------------- |
| Ruta de contenido          | LightCMS lee y escribe los archivos Markdown correctos          |
| Cuadro frontal             | Los campos requeridos coinciden con su tema/plantillas SSG      |
| Activos                    | Imágenes subidas al directorio estático/multimedia esperado     |
| Desplegar pipeline         | Un commit activa una compilación exitosa del sitio              |
| Comportamiento de borrador | Los mensajes borradores se comportan como se esperaba en tu SSG |
