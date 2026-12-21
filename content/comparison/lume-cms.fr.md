---
title: 'Lume : Générateur de Site Statique pour Deno'
description: >-
  Un aperçu de Lume, un générateur de site statique pour Deno: formats de contenu, options de gabarit, plugins, et quand il convient à votre projet.
date: '2026-10-14T15:40:00Z'
draft: Faux
tags:
  - ssg
  - lume
  - deno
  - sites statiques
slug: lume-cms
---

[Lume](https://lume.land/) est un générateur de site statique construit pour l'écosystème Deno. Il génère du HTML statique à partir de fichiers de contenu, de modèles et de données, ce qui le rend adapté aux blogs, , et d'autres sites de contenu qui peuvent être déployés sur un CDN.

![null](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-255bd6.webp)

## What [Lume](https://lume.land/) provides


| Zone de stockage   | À quoi s'attendre                                                        | échange                                                         |
|:------------------ |:------------------------------------------------------------------------ |:--------------------------------------------------------------- |
| Temps d'exécution  | Exécute sur Deno                                                         | Plus petit écosystème que les générateurs basés sur des nœuds   |
| Formats du contenu | Markdown, fichiers de données, modèles; les plugins étendent les formats | Les options de plugin/configuration ajoutent de la complexité   |
| Templating         | Supporte plusieurs moteurs de gabarits et JSX via des plugins            | L'équipe a besoin de choisir les conventions plus tôt           |
| Sortie             | Fichiers statiques pour l'hébergement CDN/statique                       | Les fonctionnalités dynamiques nécessitent des services séparés |


## When [Lume](https://lume.land/) is a good fit

[Lume](https://lume.land/) est un choix raisonnable si votre équipe utilise déjà Deno et veut un générateur de site statique avec des modèles flexibles et un pipeline de plugin. Il est moins convaincant que votre équipe dépend de l'écosystème Node/npm, des flux de travail Eleventy/Hugo/Astro existants ou d'un grand marché de thèmes.

## [Lume](https://lume.land/) et l'édition de contenu

[Lume](https://lume.land/) gère la génération du site, pas l'édition de contenu. Si les auteurs ont besoin d'une interface dans un navigateur, appairez [Lume](https://lume.land/) avec un CMS basé sur Git qui communique Markdown ou des fichiers de contenu compatibles au dépôt.

Pour des comparaisons plus larges des SNG, voir [les meilleurs générateurs de sites statiques en 2026](/blog/best-static-site-generators/) et [Eleventy vs. Astro](/blog/eleventy-vs-astro/).
