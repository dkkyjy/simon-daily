# LLM UI 异味及如何避免

**日期：** 2026-12-07 05:33 UTC
**链接：** https://simonwillison.net/2026/Dec/7/llm-ui-smells/
**标签：** ai, generative-ai, llms, claude

---

> *摘要：LLM UI 异味及如何避免
每个人都熟悉 LLM 生成文本的特征——"worth naming"、"No X, no Y"、"that's why X mattered"等。你越依赖 Claude 这类工具来帮*

# [Simon Willison 的网络日志](/)

[新闻通讯](/newsletters/)

**赞助商：** Oracle —— 给你的 AI 一个所有工具都能通过 MCP 共享的第二大脑。[打造你的大脑](https://fandf.co/4jjPySW)

2026 年 12 月 7 日 - 链接博客

**[LLM UI 异味及如何避免](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb)**（[来源](https://news.ycombinator.com/item?id=50783703 "Hacker News")）每个人都熟悉 LLM 生成文本的特征——"worth naming"、"No X, no Y"、"that's why X mattered"，[等等](https://tools.simonwillison.net/llm-cliche-highlighter)。你越依赖 Claude 这类工具来协助 UI 设计，就越会注意到这些特征也出现在了这个场景中。

Taylor Finley 在这个实用的 Gist 中收集了一堆这样的特征。其中有很多我在[我自己的实验](https://tools.simonwillison.net/)中也遇到过：

* **等宽字体"眉标"与战术家具（Tactical Furniture）** —— 那些奇怪的全大写小标题，Claude 喜欢在页面或章节顶部放置的那种。
* **文案与标题中的上下文泄漏（Context Leakage）** —— 模型总是忍不住在任何使用 `<input tye="file">` 且不上传到服务器的工具中添加"所有文件均在你的浏览器中本地处理"。
* **"指甲"卡片与卡片套娃（Card Inception）** —— Claude 喜欢那种顶部带彩色弧形边框的卡片！
* **表演性营销文案** —— Taylor 将其描述为"每个界面读起来都像一个缺乏自信的初创公司落地页"。

这个 Gist [被设计](https://news.ycombinator.com/item?id=50783703#50785494)为可以粘贴给智能体，让它执行一次审查。我在自己的一个项目上试了试，它发现了我还没有彻底清除的东西。

发布于 [2026 年 12 月 7 日](/2026/Dec/7/) 上午 5:33

## 近期文章

* [一个通过 Cohere Transcribe 2 运行实时转录的 Web 应用](/2026/Dec/7/transcribe-2/) - 2026 年 12 月 7 日
* [Lenny's Podcast：编程已被解决——那我们该做什么？](/2026/Nov/29/lennys-podcast/) - 2026 年 11 月 29 日
* [代码驱动的 AI 插图比专用图像模型生成的图像更有用](/2026/Nov/28/code-driven-ai-illustrations/) - 2026 年 11 月 28 日
* [十二个月内的三个 LLM 拐点](/2026/Nov/24/llm-inflection-points/) - 2026 年 11 月 24 日

这是 Simon Willison 的一篇**链接文章**，发布于 [2026 年 12 月 7 日](/2026/Dec/7/)。

[ai
2,351](/tags/ai/)
[generative-ai
2,086](/tags/generative-ai/)
[llms
2,050](/tags/llms/)
[claude
332](/tags/claude/)

### 每月简报

赞助我 **$10/月**，即可获得一份精心整理的邮件摘要，涵盖当月最重要的 LLM 进展。

付钱让我给你发更少的邮件！

[赞助并订阅](https://github.com/sponsors/simonw/)

* [披露声明](/about/#disclosures)
* [版本说明](/about/#about-site)
* ©
* [2002](/2002/)
* [2003](/2003/)
* [2004](/2004/)
* [2005](/2005/)
* [2006](/2006/)
* [2007](/2007/)
* [2008](/2008/)
* [2009](/2009/)
* [2010](/2010/)
* [2011](/2011/)
* [2012](/2012/)
* [2013](/2013/)
* [2014](/2014/)
* [2015](/2015/)
* [2016](/2016/)
* [2017](/2017/)
* [2018](/2018/)
* [2019](/2019/)
* [2020](/2020/)
* [2021](/2021/)
* [2022](/2022/)
* [2023](/2023/)
* [2024](/2024/)
* [2025](/2025/)
* [2026](/2026/)
