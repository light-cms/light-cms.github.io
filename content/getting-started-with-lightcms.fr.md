---
title: Commencer avec LightCMS
description: >-
  Apprenez comment démarrer avec LightCMS, connecter votre compte GitHub et commencer à écrire avec un générateur de site statique.
date: "2026-11-22T11:47:03Z"
taxonomies:
  tags:
    - lightcms
    - git
    - github
    - sites statiques
draft: Faux
---

[LightCMS](https://lightcms.me) est un système de gestion de contenu (cms) basé sur git pour les sites statiques.

Modifiez les fichiers Markdown avec le schéma de la matière frontale directement dans votre navigateur, puis livrez les modifications sur GitHub. Votre pipeline de construction et de déploiement actuel gérera automatiquement le reste.

### Avant de commencer

Ce dont vous avez besoin pour commencer:

- A GitHub account.
- Un pipeline statique de déploiement du site tel que GitHub Actions, Cloudflare Pages, Netlify, ou Vercel.
- Le bot Lightcms est installé dans le dépôt statique du site.

### Configurez les étapes

1. Connectez-vous avec un fournisseur de support LightCMS.
2. Give [LightCMS](https://lightcms.me) Access to the repository that holds your site content.
3. Choisissez où vivent vos publications, vos pages et vos ressources.
4. Créez ou éditez un post, y compris la première question dont votre générateur de site a besoin.
5. Publiez le changement, puis vérifiez que votre pipeline CI/CD compile et déploie le site.

## Que vérifier après l'installation

| Contrôler                 | Résultat attendu                                                |
|:------------------------- |:--------------------------------------------------------------- |
| Chemin du contenu         | LightCMS lit et écrit les bons fichiers Markdown                |
| Marchandise avant         | Les champs obligatoires correspondent à votre thème/modèle SSG  |
| Actifs                    | Téléchargement d'images dans le répertoire static/media attendu |
| Déployer le pipeline      | Un commit déclenche une construction de site réussie            |
| Comportement du brouillon | Les brouillons se comportent comme prévu dans votre SSG         |
