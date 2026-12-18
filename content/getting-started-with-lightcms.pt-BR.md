---
title: Primeiros passos com LightCMS
description: >-
  Saiba como começar com o LightCMS, conecte sua conta no GitHub e comece a escrever com um gerador de site estático.
date: "2026-11-22T11:47:03Z"
taxonomies:
  tags:
    - luzes
    - git
    - github
    - estático-sítios
draft: Falso
---

[LightCMS](https://lightcms.me) É um sistema de gerenciamento de conteúdo baseado no git (cms) para sites estáticos.

Edite arquivos do Markdown com esquema de questão frontal diretamente no seu navegador, e então commit as alterações no GitHub. A compilação e pipeline de implantação existentes irão lidar automaticamente com o resto.

### Antes de começar

O que você precisa começar:

- A GitHub account.
- Um pipeline de deploy de site estático como GitHub Actions, Cloudflare Pages, Netlify ou Vercel.
- Lightcms bot instalado no repositório estático.

### Configurar passos

1. Entrar com suporte a um provedor LightCMS.
2. Dê ao [LightCMS](https://lightcms.me) acesso ao repositório que contém o conteúdo do seu site.
3. Escolha onde suas publicações, páginas e arquivos moram.
4. Crie ou edite uma publicação, incluindo a frente das necessidades do gerador do seu site.
5. Publique a mudança, em seguida, verifique se sua pipeline CI/CD constrói e implementa o site.

## O que verificar após a configuração

| Verificar                 | Resultado esperado                                          |
|:------------------------- |:----------------------------------------------------------- |
| Caminho do conteúdo       | O LightCMS lê e escreve os arquivos Markdown corretos       |
| Material inicial          | Os campos obrigatórios correspondem ao seu tema/modelos SSG |
| Mídias                    | Upload de imagens para o diretório estático/mídia esperado  |
| Implantar pipeline        | Um commit aciona uma compilação de sites com sucesso        |
| Comportamento do rascunho | Mensagens de rascunho se comportam como esperado no seu SSG |
