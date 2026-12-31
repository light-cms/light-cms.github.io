---
title: Hébergement de Lightcms
description: Comment héberger les lightcms
date: '2026-12-31T17:28:59Z'
draft: Faux
keywords:
  - lightcms
  - auto-hébergement
  - lightcms d'auto-hébergement
  - sveltekit
  - vercel
tags:
  - lightcms
  - soi-même
  - hébergement
  - vercel
  - Ouvert
  - source
isCJKLanguage: Faux
headless: Faux
slug: lightcms d'hébergement automatique
---

LightCMS est construit avec SvelteKit et la chaîne de compilation Vite+ est utilisée pour le développement, SvelteKit est neutre en matière de développement. This guide covers  
its required configuration; deployment steps depend on your hosting provider.

## Exigences

- Bun, correspondant à la version déclarée dans `package.json`.
- Une base de données PostgreSQL.
- Une application OAuth GitHub pour se connecter.
- Une origine publique HTTPS pour la production, comme `https://cms.example.com`.

## Configurer les variables d'environnement

Définissez ces variables dans les paramètres d'environnement de votre plateforme de déploiement. Do not commit production secrets to the repository.


| Variable               | Objectif                                                |
| ---------------------- | ------------------------------------------------------- |
| `METTEUR_AUTH_URL`     | Origine publique absolue de votre déploiement LightCMS. |
| `BETTER_AUTH_SECRET`   | Secret aléatoire pour Meilleure Auth.                   |
| `DATABASE_URL`         | Chaîne de connexion PostgreSQL.                         |
| `GITHUB_CLIENT_ID`     | GitHub OAuth client ID.                                 |
| `GITHUB_CLIENT_SECRET` | GitHub OAuth client secret.                             |


Les intégrations optionnelles peuvent nécessiter des variables supplémentaires. Passez en revue `.env.example` et les paramètres de l'application avant d'activer les services tels que l'AI, l'email, l'observabilité ou les webhooks d'applications GitHub.

## Configurer GitHub OAuth

Créez une application OAuth GitHub et définissez son URL de rappel d'autorisation à `<BETTER_AUTH_URL>/api/auth/callback/github`, remplaçant `<BETTER_AUTH_URL>` par l'origine réelle de votre déploiement. Par exemple :

```text
https://cms.example.com/api/auth/callback/github
```

Définissez l'ID client de l'application et le client secret comme `GITHUB_CLIENT_ID` et `GITHUB_CLIENT_SECRET` dans votre environnement de déploiement.

## Exécuter localement

Installez les dépendances et démarrez le serveur de développement :

```bash
bun installez
bun run dev
```

Fournissez les variables requises dans votre environnement local. Utilisez une base de données locale PostgreSQL et une origine locale absolue comme `http://localhost:5173` pour `BETTER_AUTH_URL`.

## Construire et déployer

Créer une production avec :

```bash
version de bun run
```

Déployer avec l'adaptateur et l'exécutable pris en charge par votre hôte. Le dépôt inclut la configuration de Vercel dans `vercel. son`; sur Vercel, connectez le dépôt , définissez les variables d'environnement requises pour chaque environnement, et déployez le projet. Pour un autre hôte, confirmez que son adaptateur SvelteKit est configuré et prend en charge les API d'exécution utilisées par LightCMS.

Après le déploiement, vérifiez que le site se charge via HTTPS, la connexion GitHub renvoie à votre site, et le CMS peut se connecter à la base de données configurée et à l'intégration GitHub .

## Sécurité de production

- Utilisez une entropie `BETTER_AUTH_SECRET` et limitez l'accès à celle-ci.
- Conserver les identifiants de base de données et OAuth côté serveur ; ne pas les exposer à travers les variables d'environnement public .
- Utilisez HTTPS en production et définissez `BETTER_AUTH_URL` à l'origine canonique.
- Configurez les sauvegardes de base de données et les contrôles d'accès via votre fournisseur de bases de données.
