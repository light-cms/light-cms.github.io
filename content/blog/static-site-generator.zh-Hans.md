---
title: 静态站点生成器是什么？
description: >-
  一个静态站点生成器在部署前将Markdown和模板编译成HTML、CSS和JavaScript。学习如何构建工作、福利和交易。
date: '2026-11-16T08:58:17.908Z'
draft: false
keywords:
  - 什么是静态站点生成器
  - 静态站点生成器
  - ssg 已解释
  - 静态站点如何工作
  - 渲染前 html
tags:
  - ssg
  - 闪光
  - 乌戈文
  - astro
  - jamstack
slug: 静态站点生成器
image: >-
  https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-4cbd75.webp
---

一个静态站点生成器 (SSG) 在部署前将内容文件、模板和资源编译成静态HTML、CSS 和 JavaScript 。构建步骤不是动态渲染每个页面，而是生成一个 CDN 或 web 服务器能够直接发送的文件。

## 一个静态站点生成器如何工作

```text
内容（Markdown + 前置信息）
模板和组件
资源和配置
        │
        ▼
    SSG 构建
        │
        ▼
 public/ 或 dist/
        │
        ▼
 CDN / 静态托管
```

典型的静态站点生成器做了一些事情：

1. **读取内容：** Parses Markdown and frontmatter元数据，如标题、日期、标签和草稿状态。
2. **应用模板：** 地图内容到页面、列表、分类和源的布局。
3. **生成输出:** 写入 HTML 页面，RSS 源，站点地图和搜索索引。
4. **副本assets:** 移动图像、字体和静态文件到输出目录。

## B. 利益和交易


| 福利       | 为什么重要？               | 关闭交易                         |
|:-------- |:-------------------- |:---------------------------- |
| 快速交付     | 预建文件可以从 CDN 缓存       | 每次更改后需要构建步骤                  |
| 较小的运行时地面 | 页面无需运行时间或数据库         | 动态功能需要浏览器中的 API 或 JavaScript |
| 可携带性     | 内容常常作为普通Markdown文件使用 | 模板和插件生态系统因生成器而变化             |


静态场地发电机在博客、文件和组合场址上运作良好。当每个请求需要在服务器上个性化渲染或实时数据库查询时，它们不太合适。

## 常用静态场址生成

受欢迎的SSG包括Astro、Hugo、Zola、Eleventy、Jekyl和SvelteKit。比较而言，请参阅 [2027](/blog/best-static-site-generators/)

 最佳静态站点生成器。</p> 

![静态站点生成器](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-4cbd75.webp)



## 基于 git 的 CMS 符合哪种条件

一个 SSG 处理渲染和基于 git 的 CMS 处理作者，通过给编辑器一个将Markdown 转换到资源库的浏览器接口来授予作者权限。这将使非开发人员可以访问内容编辑时静态推送。请参阅 [LightCMS是什么？](/blog/what-is-lightcms/) 个例子。

[学习如何用静态站点生成器建立一个更绿色的网站。](https://blogs.lightcms.me/blog/greener-web-static-sites/)
