---
title: "Qu'est-ce qu'un CMS basé sur Git ?"
description: "Un CMS basé sur Git stocke le contenu en tant que fichiers dans un dépôt Git et transforme les actions de l'éditeur en commits."
date: "2026-10-16T10:50:00.000Z"
draft: Faux
tags:
  - git
  - cms
  - sites statiques
  - markdown
slug: git-based-cms-explained
---

Un CMS basé sur Git stocke le contenu en tant que fichiers dans un dépôt Git au lieu des lignes dans une base de données. Les auteurs modifient le contenu dans une interface visuelle, et le CMS les enregistre au fur et à mesure que Git communique ces changements. Un générateur de site statique ou un pipeline de construction lit ensuite les fichiers et produit le site.

## Comment fonctionne une architecture CMS basée sur Git

Dans un CMS traditionnel, le contenu vit généralement dans une base de données et l'application affiche des pages au moment de chaque requête. Dans un CMS basé sur Git, la création est séparée de la livraison.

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

| Composant              | Rôle dans un CMS basé sur Git                                                    |
|:---------------------- |:-------------------------------------------------------------------------------- |
| Dépôt Git              | Stocke les fichiers de contenu, l'historique et les métadonnées de collaboration |
| Éditeur CMS            | Fournit une interface d'écriture et crée des commits ou des pull requests        |
| Construire un pipeline | Convertit les fichiers source en sortie statique déployable                      |
| CDN/hôte               | Servir les fichiers construits aux lecteurs                                      |

## Que se passe-t-il lorsque vous publiez

Publier dans un CMS basé sur Git écrit généralement un fichier Markdown avec une première matière et le communique dans le référentiel.

```markdown
---
title: "Expédier le nouveau tableau de bord"
date: 2026-10-16T09:00:00Z
brouillon : faux
tags:
  - produit
---

Notre tableau de bord redessiné est maintenant en ligne pour tous les utilisateurs.
```

Cette validation peut fournir la persistance du contenu, une piste d'audit, une sauvegarde à distance via votre hôte Git et un déclencheur de déploiement pour CI/CD. Le comportement exact dépend du flux de travail CMS et du référentiel.

## Avantages du stockage du contenu dans Git

Git fournit des fonctionnalités de workflows de contenu que les CMS de base de données implémentent souvent séparément :

- Historique des révisions : Les différences montrent ce qui a changé dans un fichier, qui l'a changé et quand.
- Rollback : Vous pouvez annuler un commit spécifique ou restaurer un fichier sans revenir en arrière du contenu.
- Flux de travail de révision : Les succursales et les demandes de fusion peuvent appuyer la revue éditoriale avant la publication.
- Portabilité : Les fichiers Markdown peuvent se déplacer entre les générateurs de sites statiques et les fournisseurs d'hébergement avec moins d'étapes de migration que les exportations de bases de données propriétaires.

## Echanges et limitations

Les CMS basés sur Git conviennent parfaitement aux blogs, à la documentation et aux sites de marketing. Ils ne sont pas adaptés à chaque produit.

- **No runtime content queries:** Static builds do not provide database queries for each request by default. Un contenu adapté à chaque utilisateur ou à un contenu hautement relationnel a généralement besoin d'un backend d'application ou d'un CMS soutenu par une base de données.
- **Build latency:** Publishing requires a build and deploy step. Pour de nombreux sites, c'est acceptable, mais il est plus lent que l'édition d'une base de données en direct.
- **Merge conflicts:** Two people editing the same file can create conflicts. Les flux de travail par fichier de post-production réduisent le risque.
- **Permission granularity:** Git permissions usually apply to repositories or branches, not individual fields.

Mon opinion est que la gestion de contenu basée sur Git est la meilleure valeur par défaut pour les sites éditoriaux où le contenu devrait être portable, modifiable, et déployable en tant que fichiers statiques. Le contre-argument est que les équipes opérationnelles qui ont besoin d'une collaboration en direct, d'autorisations complexes ou de données dynamiques peuvent passer plus de temps à travailler autour de Git que d'en bénéficier.

## Ce qu'il faut évaluer dans un CMS basé sur Git

1. **Editor quality**: Check whether writers can edit comfortably without touching raw Git commands.
2. **Front matter handling:** Confirm the CMS preserves your existing fields and formats.
3. **Publishing model:** Decide whether you need direct commits, pull requests, or draft branches.
4. **Lock in risk**: Make sure your content remains usable as plain files if you stop using the CMS.

For product comparisons, see [Top Git based CMS Platforms](/comparison/top-git-cms) and [Git based vs. Traditional Headless CMS](/blog/headless-vs-git-based-cms/).
