---
title: "基于 Git 的 CMS 是什么？"
description: "基于 Git 的 CMS 将内容存储在 Git 存储库中，并将编辑器动作变成提交。"
date: "2026-10-16T10:50:00.000Z"
draft: false
tags:
  - git
  - 厘米
  - 静态站点
  - markdown
slug: git-based-cms-explained
---

基于 Git 的 CMS 将内容存储在 Git 存储库中，而不是数据库中的行。作者在视觉界面编辑内容，CMS将这些更改保存为 Git 提交。一个静态站点生成器或构建管道然后读取文件并制作站点。

## 基于 Git 的 CMS 架构如何工作

在传统的 CMS 中，内容通常存放在数据库中，应用程序在每次请求时都会呈现页面。在以吉特为基础的CMS中，作者与交货分开。

```text
Writer -> Visual editor -> Git commit (Markdown + front matter)
                                │
                                ▼
                        Git repository
                                │
                                ▼
                   CI/CD build (Astro, Hugo, Zola, etc.)
                                │
                                ▼
                  Static files -> CDN -> Reader
```

| 组件     | 基于 Git 的 CMS 中的角色  |
|:------ |:------------------ |
| Git 仓库 | 存储内容文件、历史记录和协作元数据  |
| CMS编辑器 | 提供一个写入接口并创建提交或拉取请求 |
| 构建管道   | 将源文件转换为可部署的静态输出    |
| CDN/主机 | 为读者服务内置文件          |

## 当您发布时发生什么

发布基于 Git 的 CMS 通常写入一个带前事项的Markdown 文件并将其提交到仓库中。

```markdown
---
title: "送货新仪表板"
date: 2026-10-16T09:00:00:00Z
draft: false
tags:
  - product
-

我们重新设计的仪表板现在所有用户都能使用。
```

这个承诺可以提供内容持久性、审计线索、通过你的Git主机远程备份以及部署CI/CD触发器。确切的行为取决于CMS和仓库工作流。

## 将内容存储在Git中的利益

Git 提供了数据库CMS通常单独实现的内容工作流功能：

- 修订历史: Differs 显示文件中的变化, 谁改变了, 什么时间.
- 回滚：您可以在不回滚无关内容的情况下还原特定的提交或还原文件。
- 查看工作流程：分支和拉取请求可以支持编辑审查，然后才能发布。
- 便捷性：Markdown 文件可以在静态站点发电机和主机供应商之间移动，其迁移步骤比专有数据库导出更少。

## B. 贸易利弊和限制

基于 Git 的 CMS 是一个强大的适合博客、文件和营销站点。它们不是适合每一种产品。

- **No runtime content queries:** Static builds do not provide database queries for each request by default. 针对每个用户或高度相关内容而设计的内容通常需要一个应用程序后端或一个CMS，并有一个数据库支持。
- **Build latency:** Publishing requires a build and deploy step. 对于许多站点来说，这是可以接受的，但它比编辑实时数据库记录慢了。
- **Merge conflicts:** Two people editing the same file can create conflicts. 每个帖子的工作流文件减少了风险。
- **Permission granularity:** Git permissions usually apply to repositories or branches, not individual fields.

我的判断是，基于Git的内容管理是编辑网站更好的缺省，这些网站的内容应该是可携带的。 可审核，并可作为静态文件部署。相反的论点是，需要实况协作、复杂的权限或动态数据的业务组可能花在Git周围工作的时间比得益于Git的时间多。

## 在基于 Git 的 CMS 中评价什么

1. **Editor quality**: Check whether writers can edit comfortably without touching raw Git commands.
2. **Front matter handling:** Confirm the CMS preserves your existing fields and formats.
3. **Publishing model:** Decide whether you need direct commits, pull requests, or draft branches.
4. **Lock in risk**: Make sure your content remains usable as plain files if you stop using the CMS.

For product comparisons, see [Top Git based CMS Platforms](/comparison/top-git-cms) and [Git based vs. Traditional Headless CMS](/blog/headless-vs-git-based-cms/).
