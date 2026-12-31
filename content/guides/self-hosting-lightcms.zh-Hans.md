---
title: 自托管灯光
description: 如何自主机 lightcms
date: '2026-12-31T17:28:59Z'
draft: false
keywords:
  - 闪光
  - 自机主机
  - 自托管灯具
  - sveltekit
  - 脊椎骨
tags:
  - 闪光
  - 自己
  - 主机
  - 脊椎骨
  - 打开
  - 来源
isCJKLanguage: false
headless: false
slug: 自托管灯具
---

LightCMS由 SwelteKit 构建，Vite+ 工具链用于开发，SwelteKit 在开发中是中立的供应商。本指南包含  
其所需的配置；部署步骤取决于您的主机提供商。

## B. 所需经费

- Bun, 匹配在 `package.json` 中声明的版本。
- PostgreSQL 数据库。
- GitHub OAuth 登录应用程序。
- 公共的 HTTPS 生产源，例如 `https://cms.example.com`。

## 配置环境变量

在部署平台的环境设置中设置这些变量。不要 将生产秘密提交到资源库。


| 变量                     | 目的                          |
| ---------------------- | --------------------------- |
| `BETTER_AUTH_URL`      | 您的 LightCMS 部署的绝对公共来源。      |
| `BETTER_AUTH_SECRET`   | 随机密钥更好的认证.                  |
| `DATABASE_URL`         | PostgreSQL 连接字符串。           |
| `GITHUB_CLIENT_ID`     | GitHub OAuth client ID.     |
| `GITHUB_CLIENT_SECRET` | GitHub OAuth client secret. |


可选的整合可能需要额外的变量。在启用 AI, 电子邮件, 观测性或 GitHub App webhooks 等服务之前，请先查看 `.env.example` 和应用程序设置。

## 设置 GitHub OAuth

创建一个 GitHub OAuth 应用程序，并将其授权回调URL 设置为 `<BETTER_AUTH_URL>/api/auth/callback/github`, 将 `<BETTER_AUTH_URL>` 替换为 您的部署的真正来源。例如：

```text
https://cms.example.com/api/auth/callback/github
```

在您的部署环境中，将应用程序的客户端ID和客户端秘密设置为 `GITHUB_CLIENT_ID` 和 `GITHUB_CLIENT_SECRET`

## 本地运行

安装依赖关系并启动开发服务器：

```bash
bun installing
bun 正在运行
```

在您的本地环境中提供所需的变量。使用本地的 PostgreSQL 数据库和一个绝对的本地来源，例如 `http://localhost:5173` `BETTER_AUTH_URL`

## 构建和部署

创建生产版本：

```bash
Bun 运行版本
```

部署您的主机支持的适配器和运行时间。存储库 在 `vercel中包含Vercel 配置。 son`; 在 Vercel 上，连接 仓库，为每个环境设置所需的环境变量，和 部署项目。对于另一个主机, 确认它的 SwelteKit 适配器是 配置并支持LightCMS 使用的运行时间 API。

在部署后，验证网站通过HTTPS加载，GitHub 登录返回您的网站的 和 CMS 可以连接到配置的数据库和 GitHub 集成。

## 生产安全

- 使用独特的、高惯的 `BETTER_AUTH_SECRET` 限制访问它。
- 保持数据库和 OAuth 凭据服务器端；不透露通过 公共环境变量。
- 在生产中使用 HTTPS 并设置 `BETTER_AUTH_URL` 到标准起源。
- 通过您的数据库提供商配置数据库备份和访问控制。
