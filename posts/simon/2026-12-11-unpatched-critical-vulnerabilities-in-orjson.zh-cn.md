# orjson 中尚未修复的严重漏洞

**日期：** 2026-12-11 08:30 UTC
**链接：** https://simonwillison.net/2026/Dec/11/unpatched-critical-vulnerabilities-in-orjson/
**标签：** json, python, security

---

> *Feed 摘要：orjson 中尚未修复的严重漏洞
Trail of Bits 在 orjson 这个 Python/C JSON 解析库中发现了严重漏洞，并且无法促使维护者发布修复版本*

# [Simon Willison 的网络日志](/)

[新闻通讯](/newsletters/)

2026 年 12 月 11 日 - 链接博客

**[orjson 中尚未修复的严重漏洞](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/)**。Trail of Bits 在 `orjson` 这个 Python/C JSON 解析库中发现了严重漏洞，并且无法促使维护者发布修复版本。

如果你用它来处理来自不可信来源的 JSON（这对该库来说是非常常见的用例），你应该立即采取行动。彻底移除它，或者切换到新的 [meteorjson](https://github.com/trailofbits/meteorjson) 分支，是两个不错的选择。

你还应该检查自己使用的软件或库中是否有依赖 `orjson` 的。[根据 gitranks 的数据](https://gitranks.com/package/pypi/orjson)，它是 PyPI 上第 155 受欢迎的包，每月下载量达 2.27 亿次。依赖它的包括 vLLM、AutoGPT、Streamlit、DSPy 等等。

发布于 [2026 年 12 月 11 日](/2026/Dec/11/) 上午 8:30

## 近期文章

* [dbshare.town 通过 AT Protocol 和 Bluesky 发布 SQLite 数据库](/2026/Dec/9/dbshare-town/) - 2026 年 12 月 9 日
* [一个通过 Cohere Transcribe 2 运行实时转录的 Web 应用](/2026/Dec/7/transcribe-2/) - 2026 年 12 月 7 日
* [Lenny's Podcast：编程已被解决——那我们该做什么？](/2026/Nov/29/lennys-podcast/) - 2026 年 11 月 29 日
* [代码驱动的 AI 插图比专用图像模型生成的图像更有用](/2026/Nov/28/code-driven-ai-illustrations/) - 2026 年 11 月 28 日

这是 Simon Willison 的一篇**链接帖子**，发布于 [2026 年 12 月 11 日](/2026/Dec/11/)。

[json
152](/tags/json/)
[python
1,301](/tags/python/)
[security
649](/tags/security/)

### 每月简报

赞助我 **每月 10 美元**，即可收到一份精心整理的邮件摘要，内容涵盖当月最重要的 LLM 进展。

付钱让我少发点内容！

[赞助并订阅](https://github.com/sponsors/simonw/)

* [利益披露](/about/#disclosures)
* [网站版本说明](/about/#about-site)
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
