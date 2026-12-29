---
title: O que é um Gerador do Site Estático?
description: >-
  Um gerador de site estático compila Markdown e templates em HTML, CSS e JavaScript antes da implantação. Aprenda como as construções funcionam, os benefícios e as trocas.
date: '2026-11-16T08:58:17.908Z'
draft: Falso
keywords:
  - o que é um gerador de site estático
  - gerador de site estático
  - Explicação ssg
  - como funcionam os sites estáticos
  - HTML pré-renderizado
tags:
  - ssg
  - luzes
  - hugo
  - Astro
  - jamstack
slug: gerador-estático
image: >-
  https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-4cbd75.webp
---

Um gerador estático de site (SSG) compila arquivos de conteúdo, modelos e assets em HTML estático, CSS e JavaScript antes da implantação. Em vez de renderizar cada página em cada solicitação dinamicamente, a etapa de compilação produz arquivos que um CDN ou um servidor web podem entregar diretamente.

## Como funciona um gerador de site estático

```text
Content (Markdown + front matter)
Templates and components
Assets and configuration
        │
        ▼
    SSG build
        │
        ▼
 public/ or dist/
        │
        ▼
 CDN / static host
```

Um típico gerador de site estático faz algumas coisas:

1. **Lê conteúdo:** Analisa os metadados Markdown e frontmatter como título, data, tags e rascunho de status.
2. **Aplica modelos:** Mapeia o conteúdo para layouts para páginas, listas, taxonomias e feeds.
3. **Gera saída:** Escreve páginas HTML, feeds RSS, sitemaps e índices de pesquisa.
4. **Copies assets:** Move imagens, fontes e arquivos estáticos no diretório de saída.

## Benefícios e trocas


| Benefício                    | Por que isso importa                                                 | Operação desligada                                                  |
|:---------------------------- |:-------------------------------------------------------------------- |:------------------------------------------------------------------- |
| Entrega rápida               | Arquivos pré-construídos podem ser servidos a partir de um cache CDN | Uma etapa de compilação é necessária após cada alteração            |
| Superfície de execução menor | Não é necessário tempo de execução ou banco de dados para páginas    | Recursos dinâmicos precisam de APIs ou JavaScript no navegador      |
| Portabilidade                | O conteúdo frequentemente vive como arquivos Markdown simples        | Os ecossistemas de template e plugin variam de acordo com o gerador |


Geradores de site estáticos funcionam bem para blogs, documentação e sites de portfólio. São menos adequados quando cada solicitação precisa de renderização personalizada no servidor ou de consultas ao vivo a base de dados.

## Geradores de site estáticos comuns

SSGs populares incluem Astro, Hugo, Zola, Eleventy, Jekyll e SvelteKit em modo estático. Para comparação, veja [melhores geradores de site estáticos em 2027](/blog/best-static-site-generators/).

![gerador de site estático](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-4cbd75.webp)

## Onde um CMS baseado no git se encaixa

Um SSG lida com a renderização e um CMS baseado no git manipula a autenticidade, fornecendo aos editores uma interface do navegador que compromete o Markdown ao repositório. Isto mantém a entrega estática ao tornar a edição de conteúdo acessível para pessoas que não são desenvolvedores. Veja [O que é LightCMS?](/blog/what-is-lightcms/) para um exemplo.

[Aprenda a criar uma web mais verde com geradores de site estáticos.](https://blogs.lightcms.me/blog/greener-web-static-sites/)
