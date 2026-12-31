---
title: Self-Hosting LightCMS
description: >-
  Learn how to self-host LightCMS with SvelteKit, configure GitHub OAuth and
  PostgreSQL, set required environment variables, and deploy to production safely.
date: '2026-12-31T17:28:59Z'
draft: false
slug: self-hosting-lightcms
keywords:
  - self-host lightcms
  - lightcms self-hosting guide
  - sveltekit cms deployment
  - github oauth lightcms
  - postgresql lightcms setup
tags:
  - lightcms
  - self-hosting
  - sveltekit
  - vercel
  - open-source
---

LightCMS is built with SvelteKit. This guide covers the configuration required to run your own LightCMS instance; exact deployment steps depend on your hosting provider.

## Requirements

- [Bun](https://bun.sh/), matching the version declared in `package.json`.
- A PostgreSQL database.
- A GitHub OAuth application for sign-in.
- A public HTTPS origin for production, such as `https://cms.example.com`.

## Configure environment variables

Set these variables in your deployment platform's environment settings. Do not commit production secrets to the repository.

| Variable | Purpose |
| --- | --- |
| `BETTER_AUTH_URL` | Absolute public origin of your LightCMS deployment. |
| `BETTER_AUTH_SECRET` | Random secret used by Better Auth. |
| `DATABASE_URL` | PostgreSQL connection string. |
| `GITHUB_CLIENT_ID` | GitHub OAuth client ID. |
| `GITHUB_CLIENT_SECRET` | GitHub OAuth client secret. |

Optional integrations may require additional variables. Review `.env.example` and the application settings before enabling services such as AI, email, observability, or GitHub App webhooks.

## Set up GitHub OAuth

Create a GitHub OAuth application and set its authorization callback URL to:

```text
<BETTER_AUTH_URL>/api/auth/callback/github
```

Replace `<BETTER_AUTH_URL>` with your deployment's real origin. For example:

```text
https://cms.example.com/api/auth/callback/github
```

Set the app's client ID and client secret as `GITHUB_CLIENT_ID` and `GITHUB_CLIENT_SECRET` in your deployment environment.

## Run locally

Install dependencies and start the development server:

```bash
bun install
bun run dev
```

Provide the required variables in your local environment. Use a local PostgreSQL database and an absolute local origin such as `http://localhost:5173` for `BETTER_AUTH_URL`.

## Build and deploy

Create a production build with:

```bash
bun run build
```

Deploy with the adapter and runtime supported by your host. The LightCMS repository includes Vercel configuration in `vercel.json`. On Vercel, connect the repository, set the required environment variables for each environment, and deploy the project.

For another host, confirm that the SvelteKit adapter is configured for that platform and supports the runtime APIs used by LightCMS.

After deployment, verify that:

- The site loads over HTTPS.
- GitHub sign-in returns to your site.
- LightCMS can connect to the configured database and GitHub integration.

## Production security checklist

- Use a unique, high-entropy `BETTER_AUTH_SECRET` and restrict access to it.
- Keep database and OAuth credentials server-side; do not expose them through public environment variables.
- Use HTTPS in production and set `BETTER_AUTH_URL` to the canonical origin.
- Configure database backups and access controls through your database provider.
