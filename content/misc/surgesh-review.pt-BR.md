---
title: análise surge.sh como uma plataforma de implantação
description: >-
  Primeira plataforma de publicação do CLI na web. servem e gerenciam sites diretamente no seu terminal com fluxos de trabalho rápidos, domínios personalizados e ferramentas projetadas para desenvolvedores.
date: '2026-11-29T20:22:37Z'
draft: verdadeiro
keywords: [ ]
tags:
  - aumento
  - luzes
  - código-aberto
  - cirurgião.sh
  - estático
  - Site
isCJKLanguage: Falso
headless: Falso
slug: surgesh-review-as-implantação-plataforma
---

Nós já discutimos todos os benefícios dos geradores de site estáticos e como o site estático pode nos ajudar a criar um planeta mais verde e mais conectado.

introduzindo [Surge.sh](http://surge.sh) O CDN global para seus sites estáticos.

Ser um cirurgião honesto de 14 de CDN em todo o mundo faz com que seu site se sinta igualmente rápido e suave para todos os usuários.



![nulo](https://i.ibb.co/4ZWXSJ8r/image-png.png)

o plano gratuito do cirurge não vem com nenhuma frase anexada, Mesmo para coisas comerciais e para elas são generosas com a parte que organizam o seu plano profissional é como um botão de doação disfarçada.

![nulo](https://i.ibb.co/RpRsbStc/image-png.png)

Mas a pontuação de autoridade de um site usando o subdomínio do circo é geralmente despriorizada com os subdomínios `.surge.sh`.

Se você já escolheu o seu gerador de site estático após debates e discussões. Todos podem ser implantados com um surto a partir de qualquer um deles, basta verificar se o seu site contém um arquivo `CNAME` Com o domínio como para nós é `blogs. ightcs.me`

Se fizer um site de portfólio você pode adorar ter `example.com`  —-&gt; seu site

Mas transferir uma forma de domínio apex


| subdomínio | tipo de registro | resultado                                                                |
| ---------- | ---------------- | ------------------------------------------------------------------------ |
| @          | CNAME            | Delegar domínio apex a um registro CNAME não é recomendado.              |
| WWW        | cname            | Você pode delegar o subdomínio www a um serviço usando um registro CNME. |


Se você ainda preferir essa abordagem, você pode usar uma solução alternativa, redirecionando o domínio apex (exemplo.com) para [www.example.com](http://www.example.com).

```bash
.
── blog
├── CNAME
├─── makko.md
── styles. ss
─── makko.json
── modelos
─── feed.html
── post. tml
── web
    ── CNAME
    ── feed feed . tom
    ── feed.json
    ── feed feeded. ss
    ── index.html
    ── makko. tml
    ── makko.md
    ── styles.css
```



criar um arquivo `CNAME` de preferência com o diretório estático



> [~f4bdb05de2d85f25.surge.sh~~](http://f4bdb05de2d85f25.surge.sh) —&gt; mude para o seu domínio. www.exemplo.com



e alterar o arquivo de configuração
