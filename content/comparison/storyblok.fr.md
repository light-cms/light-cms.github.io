---
title: LightCMS vs Storyblok Écriture de contenu vs pages de construction
description: >-
  Comparer LightCMS et Storyblok: documenter d'abord l'édition Markdown stockée dans Git par rapport à un CMS visuel basé sur des blocs pour la composition des pages.
date: "2026-10-16T12:10:00Z"
draft: Faux
tags:
  - lightcms
  - storyblok
  - cms
  - Comparaison
  - sans tête
slug: lightcms-vs-storyblok
---

### [Storyblok](https://www.storyblok.com/) et LightCMS ont tous deux une édition de contenu visuel. Ils sont cependant construits autour de différents workflows.

[Storyblok](https://www.storyblok.com/) utilise des blocs. Les éditeurs rassemblent des pages à partir de composants réutilisables et prévisualisent les changements au fur et à mesure qu'ils fonctionnent. LightCMS passe d'abord le document. Vous écrivez et gérez le contenu en tant que fichiers Markdown stockés dans Git.

![null](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-2419f2.webp)

Ce que vous éditez des formes que l'on a un sens. Une page marketing avec plusieurs sections et composants réutilisables a besoin de quelque chose de différent qu'un article étendu avec des exemples de code, des images et de la documentation.

## Comment ils fonctionnent

[Storyblok](https://www.storyblok.com/) is a hosted headless CMS. Le contenu vit dans les blocs structurés. Les éditeurs utilisent une interface visuelle. Votre frontend attire le contenu à travers une API et le rend en pages.

LightCMS est basé sur Git. Conçu pour les générateurs de sites statiques. Le contenu vit sous la forme de fichiers Markdown avec une première question dans un dépôt Git. Les éditeurs utilisent une interface de style de document pour créer et mettre à jour le contenu. Les modifications vont dans le dépôt et seront traitées par le flux de travail de construction de votre site.

## When [Storyblok](https://www.storyblok.com/) Works

[Storyblok](https://www.storyblok.com/) brille lorsque la structure de la page et la disposition de la matière dans le processus d'édition.

Les équipes de marketing qui construisent des pages de destination peuvent avoir besoin de réorganiser les sections, de mettre à jour les grilles de fonctionnalités ou de changer les appels à l'action sans toucher au code du front-end. Les modèles de contenu basés sur des composants prennent en charge ce workflow.

L'aperçu visuel est une autre victoire. Les éditeurs voient à quoi ressemblent les changements de contenu sur la page avant de publier.

Mais cette approche a un compromis. Le contenu doit correspondre aux composants définis par votre équipe de développement. Les articles ou la documentation directs n'ont pas toujours besoin de cette structure supplémentaire.

## Quand LightCMS fonctionne

LightCMS adopte une approche d'écriture traditionnelle. Vous n'assemblez pas de pages à partir de composants. Les éditeurs travaillent dans une interface de style de document en utilisant des en-têtes, des listes, des tables, des images et des blocs de code.

Idéal pour les blogs, les articles techniques, les tutoriels et les sites de documentation où le contenu est plus important que la composition des pages.

Le stockage du contenu dans Git présente de réels avantages. Les fichiers Markdown vivent en dehors du CMS. Vous les suivez à travers le contrôle de version. Vous pouvez les utiliser avec différents générateurs de site statique. Downside : ce workflow a besoin de quelques connaissances de Git et de la génération statique du site. Toutes les équipes éditoriales n'ont pas cela.

Vous n'obtenez pas non plus la création de pages avec des composants que [Storyblok](https://www.storyblok.com/) offre.

## Choix entre eux

Ce qui importe, c'est la façon dont votre site Web est maintenu et ce que vos éditeurs doivent faire.

[Storyblok](https://www.storyblok.com/) a un sens si vous voulez un constructeur de pages visuelles, des composants de contenu réutilisables et une plate-forme de gestion de contenu hébergée.

LightCMS a un sens si vous travaillez principalement avec Markdown, utilisez un générateur de site statique et que vous voulez du contenu à côté de votre code dans Git.

Ni l'un ni l'autre ne couvre chaque cas d'utilisation de la même façon. [Storyblok](https://www.storyblok.com/) donne plus de flexibilité pour la composition des pages visuelles. LightCMS se concentre sur l'édition de documents et le contenu géré par Git.

Commencez par regarder vos dix dernières pages publiées. La plupart des pages marketing avec des mises en page différentes? Le CMS basé sur des blocs s'adapte probablement mieux. La plupart des articles, des tutoriels ou de la documentation? Le CMS orienté Document est la correspondance la plus forte.

Vous pouvez également consulter LightCMS vs Contentful et LightCMS vs Sanity pour voir comment les autres approches CMS comparent.

![storyblock vs lightcms](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-2a5948.webp "bloc lightcms vs story")
