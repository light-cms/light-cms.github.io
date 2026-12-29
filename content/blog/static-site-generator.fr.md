---
title: Qu'est-ce qu'un générateur de site statique?
description: >-
  Un générateur de site statique compile Markdown et les modèles en HTML, CSS et JavaScript avant le déploiement. Apprenez comment construire du travail, des avantages et des échanges.
date: '2026-11-16T08:58:17.908Z'
draft: Faux
keywords:
  - quel est un générateur de site statique
  - générateur de site statique
  - ssg expliqué
  - comment fonctionnent les sites statiques
  - prérendu html
tags:
  - ssg
  - lightcms
  - hugo
  - astro
  - jamstack
slug: Générateur de site statique
image: >-
  https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-4cbd75.webp
---

Un générateur de site statique (SSG) compile les fichiers de contenu, les modèles et les actifs en HTML statique, CSS et JavaScript avant le déploiement. Au lieu de rendre dynamiquement chaque page à chaque requête, l'étape de compilation produit des fichiers qu'un CDN ou un serveur web peut livrer directement.

## Comment fonctionne un générateur de site statique

```text
Contenu (Markdown + Front matter)
Modèles et composants
Actifs et configuration

        Ω
    SSG build
        文

 public/ ou dist/
        文
        ★
 CDN / hôte statique
```

Un générateur de site statique typique fait quelques choses:

1. **Lit le contenu :** Analyse les métadonnées Markdown et frontmatter telles que le titre, la date, les balises et le statut de brouillon.
2. **Applique des modèles :** Maps de contenu aux mises en page des pages, des listes, des taxonomies et des flux.
3. **Generates output:** Writes HTML pages, RSS feeds, sitemaps, and search indexes.
4. **Copie les actifs :** Déplace les images, les polices et les fichiers statiques dans le répertoire de sortie.

## Avantages et transactions


| Avantages                     | Pourquoi cela compte-t-il                                            | Échange                                                                             |
|:----------------------------- |:-------------------------------------------------------------------- |:----------------------------------------------------------------------------------- |
| Livraison rapide              | Les fichiers précompilés peuvent être servis à partir d'un cache CDN | Une étape de compilation est nécessaire après chaque modification                   |
| Surface de course plus petite | Aucun runtime ou base de données nécessaire pour les pages           | Les fonctionnalités dynamiques ont besoin d'API ou de JavaScript dans le navigateur |
| Portabilité                   | Le contenu vit souvent comme des fichiers Markdown simples           | Les écosystèmes de modèles et de plugins varient selon le générateur                |


Les générateurs de sites statiques fonctionnent bien pour les blogs, la documentation et les sites de portefeuille. Elles sont moins adaptées lorsque chaque requête nécessite un rendu personnalisé sur le serveur ou une requête de base de données en direct.

## Générateurs de sites statiques communs

Les SSG populaires sont Astro, Hugo, Zola, Eleventy, Jekyll et SvelteKit en mode statique. For a comparison, see [Best Static Site Generators in 2027](/blog/best-static-site-generators/).

![générateur de site statique](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-4cbd75.webp)

## Où un CMS basé sur git s'adapte

Un SSG gère le rendu et un CMS basé sur git gère la création en donnant aux éditeurs une interface de navigateur qui communique Markdown dans le dépôt. Cela maintient la distribution statique tout en rendant l'édition de contenu accessible aux personnes qui ne sont pas des développeurs. Voir [Qu'est-ce que LightCMS ?](/blog/what-is-lightcms/) pour un exemple.

[Apprenez à construire un web plus écologique avec des générateurs de sites statiques.](https://blogs.lightcms.me/blog/greener-web-static-sites/)
