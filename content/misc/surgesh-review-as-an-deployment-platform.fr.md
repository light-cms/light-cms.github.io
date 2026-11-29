---
title: analyse de surge.sh en tant que plateforme de déploiement
description: >-
  CLI première plateforme de publication pour le web. servir et gérer les sites Web directement depuis votre terminal avec des flux de travail de publication rapide, des domaines personnalisés et des outils conçus pour les développeurs.
date: '2026-11-29T20:22:37Z'
draft: vrai
keywords: [ ]
tags:
  - poussée
  - lightcms
  - Source opensource
  - chirurgien.sh
  - statique
  - site web
isCJKLanguage: Faux
headless: Faux
slug: surgesh-review-as-an-deployment-platform
---

Nous avons déjà discuté de tous les avantages des générateurs de sites statiques et comment les sites statiques peuvent nous aider à créer une planète plus verte et plus connectée.

introducing [Surge.sh](http://surge.sh) The global CDN for your static sites.

Pour être honnête 14 15 CDN partout dans le monde, votre site se sent aussi rapide et lisse pour tous les utilisateurs.



![null](https://i.ibb.co/4ZWXSJ8r/image-png.png)

le plan gratuit de chirurgien est fourni sans cordes, Même pour les choses commerciales et ils sont généreux avec la partie d'hébergement leur plan pro est comme un bouton de don déguisé.

![null](https://i.ibb.co/RpRsbStc/image-png.png)

Mais le score d'autorité d'un site en utilisant le sous-domaine du chirurgien est généralement dépriorisé avec les sous-domaines `.surge.sh`.

Si vous aviez déjà choisi votre générateur de site statique après débats et discussions. Tous peuvent être déployés en poussant de n'importe lequel d'entre eux, assurez-vous simplement que votre site contient un fichier `CNAME` Avec le domaine comme pour nous c'est `blogs. ightcms.me`

Si vous créez un site de portefeuille, vous pouvez aimer avoir `example.com`  —-&gt; votre site

Mais le transfert d'un domaine apex comme


| sous-domaine | type d'enregistrement | résultat                                                                                    |
| ------------ | --------------------- | ------------------------------------------------------------------------------------------- |
| @            | NOM                   | Déléguer le domaine apex à un enregistrement CNAME n'est pas recommandé.                    |
| www          | cname                 | Vous pouvez déléguer le sous-domaine www à un service en utilisant un enregistrement CNAME. |


Si vous préférez toujours cette approche, vous pouvez utiliser une solution de contournement en redirigeant le domaine apex (example.com) vers [www.example.com](http://www.example.com).

```bash
.
── blog
── CNAME
── makko.md
文<unk> ─ styles. ss
── makko.json
── templates
── feed.html
文<unk> ─ post. tml
<unk> ── Web
    ── CNAME
    ── feed. tom
    ── feed.json
    ── feed. ss
    ── index.html
    ── makko. tml
    ─ makko.md
    <unk> ─ styles.css
```



créer un fichier `CNAME` de préférence avec le répertoire statique



> [~~f4bdb05de2d85f25.surge.sh~~](http://f4bdb05de2d85f25.surge.sh) —&gt; changer de domaine ie. www.example.com



et changer le fichier de configuration
