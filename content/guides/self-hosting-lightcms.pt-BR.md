---
title: Autohospedagem das luzes
description: Como se hospedar lightcms
date: '2026-12-31T17:28:59Z'
draft: Falso
keywords:
  - luzes
  - Auto-hospedagem
  - Luz de hospedagem pessoal
  - sveltekit
  - Transportadora
tags:
  - luzes
  - auto
  - hospedagem
  - Transportadora
  - Aberto
  - Fonte
isCJKLanguage: Falso
headless: Falso
slug: auto-refrigerantes
---

O LightCMS é construído com ferramentas SvelteKit e Vite+ é utilizado para o desenvolvimento, o SvelteKit é neutro no que diz respeito ao desenvolvimento. Este guia cobre  
a configuração necessária; as etapas de implantação dependem do seu provedor de hospedagem.

## Requisitos

- Bun, correspondente à versão declarada em `package.json`.
- Um banco de dados PostgreSQL.
- Uma aplicação GitHub OAuth para iniciar sessão.
- Uma origem pública HTTPS para produção, como `https://cms.example.com`.

## Configurar variáveis de ambiente

Defina essas variáveis nas configurações de ambiente de sua plataforma de implantação. Não commit segredo de produção para o repositório.


| Variável                            | Objetivo                                             |
| ----------------------------------- | ---------------------------------------------------- |
| `APP_NOTIF_SETTINGS_BTN`            | Origem pública absoluta da sua implantação LightCMS. |
| `BETTER_NOTIF_SETTINGS_POPUP_TITLE` | Segredo aleatório para melhor audiência.             |
| `DATABASE_URL`                      | String de conexão PostgreSQL.                        |
| `GITHUB_CLIENT_ID`                  | GitHub OAuth client ID.                              |
| `GITHUB_CLIENT_SECRET`              | GitHub OAuth client secret.                          |


Integrações opcionais podem exigir variáveis adicionais. Revise `.env.example` e as configurações do aplicativo antes de habilitar serviços como AI, email, observability ou GitHub App webhooks.

## Configurar o GitHub OAuth

Criar um aplicativo de GitHub OAuth e definir seu URL de retorno de chamada de autorização para `<BETTER_AUTH_URL>/api/auth/callback/github`, substituindo `<BETTER_AUTH_URL>` com a origem real da sua implantação. Por exemplo:

```text
https://cms.example.com/br/api/auth/callback/github
```

Defina o ID de cliente e segredo de cliente do aplicativo como `GITHUB_CLIENT_ID` e `GITHUB_CLIENT_SECRET` no seu ambiente de implantação.

## Executar localmente

Instale as dependências e inicie o servidor de desenvolvimento:

```bash
bun install
bun run dev
```

Forneça as variáveis necessárias em seu ambiente local. Utilize um banco de dados local PostgreSQL e uma origem absoluta local como `http://localhost:5173` para `BETTER_AUTH_URL`.

## Criar e implantar

Crie uma compilação de produção com:

```bash
fundir compilação
```

Implantar com o adaptador e o tempo de execução suportado pelo seu host. O repositório inclui a configuração de Vercel no versículo `. son`; na Vercel, conectar o repositório , definir as variáveis de ambiente necessárias para cada ambiente e implantar o projeto. Para outro host, confirme seu adaptador SvelteKit está configurado e suporta as APIs de tempo de execução usadas pelo LightCMS.

Após a implantação, verifique se o site carrega por HTTPS, o login no GitHub retorna ao seu site, e o CMS pode se conectar ao banco de dados configurado e integração do GitHub .

## Produção de segurança

- Use um único e alto entropia `BETTER_AUTH_SECRET` e restrinja o acesso a ele.
- Manter o banco de dados e credenciais OAuth do servidor; não exponha-os através de variáveis de ambiente público.
- Utilize HTTPS em produção e ajuste `BETTER_AUTH_URL` para a origem canônica.
- Configure backups do banco de dados e controles de acesso através do seu provedor de banco de dados.
