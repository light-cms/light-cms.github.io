---
title: 开始使用 LightCMS
description: >-
  学习如何开始使用 LightCMS，连接您的 GitHub 帐户，并开始使用静态站点生成器撰写。
date: "2026-11-22T11:47:03Z"
taxonomies:
  tags:
    - 闪光
    - git
    - github
    - 静态站点
draft: false
---

[LightCMS](https://lightcms.me) 是一个基于 git 的内容管理系统(ms) 用于静态站点。

在您的浏览器中直接编辑带有前事项模式的Markdown文件，然后将更改提交给GitHub 您现有的构建和部署管道将自动处理其余部分。

### 开始前

您需要开始的事情：

- A GitHub account.
- 静态站点部署管道，如GitHub 行动、云层页面、网络或Vercel。
- Lightcms bot 安装到静态站点仓库中。

### 设置步骤

1. 使用提供商的 LightCMS 支持登录。
2. 允许 [LightCMS](https://lightcms.me) 访问拥有您网站内容的存储库。
3. 选择您的帖子、页面和资产所在的地方。
4. 创建或编辑一个帖子，包括你的站点生成器所需的前缀。
5. 发布更改，然后检查您的 CI/CD 管道构建和部署站点。

## 设置后验证什么

| 检查   | 预期结果                       |
|:---- |:-------------------------- |
| 内容路径 | LightCMS读取并写入正确的Markdown文件 |
| 前台事项 | 必填字段匹配您的 SSG 主题/模板         |
| 资产   | 图像上传到预期静态/媒体目录             |
| 部署管道 | 一个提交触发站点构建成功               |
| 草稿行为 | 草稿帖子在您的 SSG 中表现为预期的        |
