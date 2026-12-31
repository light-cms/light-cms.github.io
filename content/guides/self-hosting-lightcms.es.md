---
title: Lightcms de autoalojamiento
description: Cómo albergar faros
date: '2026-12-31T17:28:59Z'
draft: falso
keywords:
  - luces
  - auto alojamiento
  - faros autoalojados
  - sveltekit
  - vértice
tags:
  - luces
  - yo
  - hospedaje
  - vértice
  - abierto
  - fuente
isCJKLanguage: falso
headless: falso
slug: iluminación autosuficiente
---

LightCMS está construido con SvelteKit y la toolchain Vite+ se utiliza para el desarrollo, SvelteKit es neutral en lo que respecta al desarrollo. Esta guía cubre  
su configuración requerida; los pasos de despliegue dependen de su proveedor de alojamiento.

## Requisitos

- Bun, coincidiendo con la versión declarada en `package.json`.
- Una base de datos PostgreSQL.
- Una aplicación de GitHub OAuth para iniciar sesión.
- Un origen HTTPS público para la producción, como `https://cms.example.com`.

## Configurar variables de entorno

Establezca estas variables en los ajustes de entorno de su plataforma de implementación. Do not commit production secrets to the repository.


| Variable                  | Propósito                                          |
| ------------------------- | -------------------------------------------------- |
| `URL AUT`                 | Origen público absoluto de su despliegue LightCMS. |
| `SECRET_BTN`              | Secreto aleatorio para Mejor Auth.                 |
| `URL de la base de datos` | Cadena de conexión PostgreSQL.                     |
| `GITHUB_CLIENT_ID`        | GitHub OAuth client ID.                            |
| `GITHUB_CLIENT_SECRET`    | GitHub OAuth client secret.                        |


Las integraciones opcionales pueden requerir variables adicionales. Revise `.env.example` y la configuración de la aplicación antes de habilitar servicios como IA, correo electrónico, observabilidad o webhooks de la aplicación de GitHub.

## Configurar GitHub OAuth

Crear una aplicación de OAuth de GitHub y establecer su URL de devolución de llamada de autorización a `<BETTER_AUTH_URL>/api/auth/callback/github`, reemplazando `<BETTER_AUTH_URL>` con el origen real de tu implementación. Por ejemplo:

```text
https://cms.example.com/api/auth/callback/github
```

Establezca el ID del cliente y el secreto del cliente como `GITHUB_CLIENT_ID` y `GITHUB_CLIENT_SECRET` en su entorno de implementación.

## Ejecutar localmente

Instalar dependencias e iniciar el servidor de desarrollo:

```bash
bun install
bun run dev
```

Proporcione las variables requeridas en su entorno local. Utilice una base de datos local de PostgreSQL y un origen local absoluto como `http://localhost:5173` para `BETER_AUTH_URL`.

## Construir y desplegar

Crear una versión de producción con:

```bash
ejecutar compilación
```

Despliega con el adaptador y el tiempo de ejecución soportado por tu host. El repositorio incluye la configuración de Vercel en la versión `. son`; en Vercel, conecte el repositorio , establezca las variables de entorno requeridas para cada entorno, y despliegue el proyecto. Para otro host, confirme que su adaptador SvelteKit está configurado y soporta las APIs de tiempo de ejecución utilizadas por LightCMS.

Después de la implementación, verifique que el sitio carga a través de HTTPS, GitHub inicio de sesión devuelve a su sitio, y el CMS puede conectarse a la base de datos configurada e integración con GitHub .

## Seguridad de producción

- Usa un único y alto entropy `BETTER_AUTH_SECRET` y restringe el acceso a él.
- Keep database and OAuth credentials server-side; do not expose them through public environment variables.
- Utilice HTTPS en producción y establezca `BETTER_AUTH_URL` al origen canónico.
- Configure las copias de seguridad de la base de datos y los controles de acceso a través de su proveedor de base de datos.
