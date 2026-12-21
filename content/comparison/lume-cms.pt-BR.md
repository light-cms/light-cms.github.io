---
title: 'Lume: Um Gerador de Site Estático para Deno'
description: >-
  Uma visão geral do Lume, um gerador de site estático para Deno: formatos de conteúdo, opções de template, plugins e quando isso se encaixa no seu projeto.
date: '2026-10-14T15:40:00Z'
draft: Falso
tags:
  - ssg
  - lume
  - deno
  - estático-sítios
slug: granulado-cms
---

[Lume](https://lume.land/) É um gerador de site estático construído para o ecossistema do Deno. Ele gera HTML estático a partir de arquivos de conteúdo, modelos e dados, tornando-o adequado para blogs, documentação e outros sites de conteúdo que podem ser implantados em um CDN.

![nulo](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-255bd6.webp)

## O que [Lume](https://lume.land/) fornece


| área                 | O que esperar                                                     | operação fora                                          |
|:-------------------- |:----------------------------------------------------------------- |:------------------------------------------------------ |
| Runtime              | Executa em Deno                                                   | Ecossistema menor do que geradores baseados no nó      |
| Formatos de conteúdo | Markdown, arquivos de dados, templates; plugins estendem formatos | Escolhas de plugin/configuração adicionam complexidade |
| Modelos              | Suporta vários modelos de motores e JSX através de plugins        | A equipe precisa escolher convenções mais cedo         |
| Saída                | Arquivos estáticos para hospedagem CDN/estática                   | Recursos dinâmicos requerem serviços separados         |


## Quando [Lume](https://lume.land/) é uma boa forma

[Lume](https://lume.land/) é uma escolha razoável se sua equipe já usa Deno e quer um gerador de site estático com template flexível e um plugin pipeline. É menos convincente se seu time depende do ecossistema Node/npm, fluxos de trabalho existentes no Eleventy/Hugo/Astro ou um grande mercado de temas.

## [Lume](https://lume.land/) e edição de conteúdo

[Lume](https://lume.land/) lida com a geração do site e não com a edição do conteúdo. Se os escritores precisam de uma interface em um navegador, parear [Lume](https://lume.land/) com um CMS baseado em Git que commits Markdown ou arquivos de conteúdo compatíveis com o repositório.

Para comparações mais amplas de SSG, consulte [Melhores Geradores de Site Estático em 2026](/blog/best-static-site-generators/) e [Eleventy vs. Astro](/blog/eleventy-vs-astro/).
