---
title: LightCMS Copilot l'assistant d'écriture de l'éditeur
description: LightCMS Copilot vous aide à décrire, réécrire et polir le contenu tout en gardant la revue et la publication dans les mains humaines.
date: 2026-10-16T09:20:00.000Z
draft: Faux
tags:
  - lightcms
  - ai
  - écriture
  - flux de travail
  - cms
  - Source opensource
slug: lightcms-copilot
---

LightCMS inclut un pilote AI pour des tâches d'écriture spécifiques à l'intérieur de l'éditeur, telles que le dessin, la réécriture, l'expansion ou la correction de la grammaire. Il soutient le projet de l'auteur au lieu de remplacer le jugement éditorial ou la révision factuelle.

## Ce que le copilote est utile pour

| Tâche              | Saisie utile                                      | Revue humaine requise                                                       |
|:------------------ |:------------------------------------------------- |:--------------------------------------------------------------------------- |
| Contour            | Un thème, un public et une revendication centrale | Vérifier la structure par rapport à l'argument actuel                       |
| Rephrase           | Un paragraphe avec une signification claire       | Vérifier le ton et la précision technique                                   |
| Agrandir           | Un court point de note ou de puce                 | Supprimer le remplissage générique et les réclamations non prises en charge |
| Passe de grammaire | Un brouillon presque définitif                    | Confirmez que la signification n'a pas changé                               |

Ces actions fonctionnent mieux lorsque vous sélectionnez un texte spécifique et demandez un changement avec limite. Demander à un modèle de générer un message complet à partir d'un titre augmente le risque d'écriture générique et d'erreurs factuelles.

## Considérations du fournisseur et des données

La documentation LightCMS décrit la prise en charge des fournisseurs compatibles OpenAI. Avant d'activer les fonctionnalités d'IA, confirmez:

1. Où le texte est envoyé : quel fournisseur reçoit le texte ou les instructions sélectionnés.
2. Comment les clés sont stockées : si les clés sont stockées localement, dans votre instance, ou avec un service d'un autre fournisseur.
3. Qu'est-ce qui est enregistré : que les invités, les sorties ou la télémétrie soient conservées.
4. Ce qui est exclu : Que le front, les secrets ou les brouillons non publiés soient filtrés à partir des invités.

N'incluez pas les identifiants, les données privées des clients ou les informations sensibles non publiées dans les messages à moins que votre accord de fournisseur et votre politique interne ne le permettent.

### Garanties éditoriales

La sortie de l'IA doit être traitée comme un brouillon de texte. Vérifiez les allégations techniques, le comportement des produits, les prix, les dates et les devis avant la publication. Gardez la voix de l'auteur en réécrivant le texte généré là où il semble générique ou trop confiant.

Le compromis est la vitesse par rapport à la confiance. Amnesty International peut réduire le temps de rédaction, mais les résultats des AI non revues peuvent nuire à la crédibilité. Un workflow basé sur Git aide ici parce que les modifications restent visibles dans des diffs et peuvent être revues avant fusion ou déploiement.

Pour des conseils connexes, voir [AI Assisted Blogging: Where AI Helps and Where It Fails](/blog/ai-assisted-blogging/) et [Voice to Text Dictation in LightCMS](/blog/lightcms-voice-to-text/).
