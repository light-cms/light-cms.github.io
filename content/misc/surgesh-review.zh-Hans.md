---
title: 作为部署平台的 expage.sh 审查
description: >-
  CLI 首次发布网页平台。通过快速发布工作流、自定义域和为开发者设计的工具，直接从您的终端服务和管理网站。
date: '2026-11-29T20：22：37Z'
draft: true
keywords: [ ]
tags:
  - 增量
  - 闪光
  - 打开源
  - 外科医生.sh
  - 静态的
  - 网站
isCJKLanguage: false
headless: false
slug: 过度审查后部署平台
---

我们已经讨论了静态站点发电机的所有好处，以及静态站点如何能够帮助我们建立一个更加绿色和更加连接的地球。

为您的静态站点介绍了 [Surge.sh](http://surge.sh) 全局CDN。

为了做诚实的外科医生，全世界共有1415个CDN，使您的网站对所有用户都同样快速和顺畅。



![空的](https://i.ibb.co/4ZWXSJ8r/image-png.png)

外科手术免费计划没有附加字符串， 甚至对于商业用品，他们对托管部分慷慨解囊，他们的Pro Plan 就像一个捐赠按钮来伪装。

![空的](https://i.ibb.co/RpRsbStc/image-png.png)

但是一个使用外科员子域的网站的权威分数通常与 `.surge.sh` 子域名放开优先级。

如果您已经在辩论和讨论后选择了静态站点生成器。所有都可以从其中任何一个站点快速部署，只需确保您的站点包含一个文件 `CNAME` 与我们相同的域名是 `博客。 ightcms.me`

If making a portfolio site you may love to have `example.com`  —-&gt; your site

但转让一个顶级域名


| 子域  | 记录类型  | 结果                          |
| --- | ----- | --------------------------- |
| @   | CNAME | 不建议将顶级域委托给一个 CNAME 记录。      |
| www | 名称    | 您可以使用CNAME记录将www 子域委托给一个服务。 |


If you still prefer this approach, you can use a workaround by redirecting the apex domain (example.com) to [www.example.com](http://www.example.com).

```bash
.
├── blog
│   ├── CNAME
│   ├── makko.md
│   └── styles.css
├── makko.json
├── templates
│   ├── feed.html
│   └── post.html
└── web
    ├── CNAME
    ├── feed.atom
    ├── feed.json
    ├── feed.rss
    ├── index.html
    ├── makko.html
    ├── makko.md
    └── styles.css
```



创建一个文件 `CNAME` 最好与静态目录



> [~~f4bdb05de2d85f25.surge.sh~~](http://f4bdb05de2d85f25.surge.sh) —&gt; 更改为您的域名。www.example.com



并更改配置文件
