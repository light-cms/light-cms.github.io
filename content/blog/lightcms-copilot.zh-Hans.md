---
title: 编辑器书写助手LightCMS Copilot
description: LightCMS Copilot有助于您的提纲、重写和打磨内容，同时使评论和发布在人的手里。
date: 2026-10-16T09:20:00.000Z
draft: false
tags:
  - 闪光
  - ai
  - 写入
  - 工作流
  - 厘米
  - 打开源
slug: lightcms-copilot
---

LightCMS包含一个 AI 副本，用于编辑器中的具体写作任务，例如大纲、重写、扩展或修复语法。它支持作者的草案，而不是取代编辑判决或事实审查。

## 拷贝对什么是有用的

| 任务       | 有用的输入         | 需要进行的人力审查     |
|:-------- |:------------- |:------------- |
| 轮廓：      | A. 主题、受众和中心索赔 | 对照实际参数检查结构    |
| Rephrase | 一个含义明确的条款     | 验证音调和技术精确度    |
| 扩展       | 一个简短的笔记或小点    | 删除通用填充和不支持的索赔 |
| 语法密码     | 近期最后草稿        | 确认含义没有改变      |

当您选择特定的文本并要求进行有界限的更改时，这些操作效果最好。要求模型从标题生成一个完整的帖子会增加通用的写作和事实错误的风险。

## 提供者和数据考虑

LightCMS documentation describes support for OpenAI compatible providers. 在启用 AI 特性之前，请确认：

1. 发送文本时：哪个供应商接收选定的文本或提示。
2. How keys are stored: Whether keys are stored locally, in your instance, or with a service from another provider.
3. 记录的内容：是否保留提示、输出或遥测。
4. 被排除在外的东西：无论是前面的事情、秘密还是未出版的草稿，都应该从提示中过滤。

除非您的提供者协议和内部政策允许，否则不包括凭据、私人客户数据或未发布的敏感信息。

### 编辑保障

AI 输出应被视为草案文本。在发布前验证技术要求、产品行为、定价、日期和报价。通过重写生成的文本来保持作者的声音，因为它听起来一般或过于自信。

贸易是速度还是信任的。大赦国际可以缩短起草时间，但未经审核的大赦输出可能会损害可信度。基于 Git 的 Workflow 在这里有帮助，因为编辑仍然是可见的，可以在合并或部署前进行审查。

For related guidance, see [AI Assisted Blogging: Where AI Helps and Where It Fails](/blog/ai-assisted-blogging/) and [Voice to Text Dictation in LightCMS](/blog/lightcms-voice-to-text/).
