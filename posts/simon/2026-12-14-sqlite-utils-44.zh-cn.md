# sqlite-utils 4.4

**日期：** 2026-12-14 22:41 UTC
**链接：** https://simonwillison.net/2026/Dec/14/sqlite-utils/
**标签：** sqlite-utils, annotated-release-notes

---

> *信息流摘要：发布：sqlite-utils 4.4

table.transform() 和 table.extract() 现在接受 before_swap= 回调。你可以用它来在行被复制之后检查或修改替换表*

# [Simon Willison 的网络日志](/)

[通讯](/newsletters/)

**赞助商：** Fireworks —— 你的下一个大创意。七天。10 万美元奖金。[加入 Fireworks 超快构建马拉松](https://fandf.co/3W9Xopr)

2026 年 12 月 14 日

[发布](/elsewhere/release/)
[sqlite-utils 4.4](https://github.com/simonw/sqlite-utils/releases/tag/4.4)
—— 用于操作 SQLite 数据库的 Python CLI 工具和库

> `table.transform()` 和 `table.extract()` 现在接受 `before_swap=` 回调。你可以用它来[检查或修改替换表](https://sqlite-utils.datasette.io/en/latest/python-api.html#python-api-before-swap)，时机是在行被复制之后、但它取代原表之前。（[#1064](https://github.com/simonw/sqlite-utils/pull/1064)）

这个功能是由 GPT-6.3 Astra 建议的，目的是帮助解决[为 Datasette 实现列提取](https://simonwillison.net/2026/Dec/14/refactoring-tables/)时的一个边缘情况。

发布于 [2026 年 12 月 14 日](/2026/Dec/14/) 晚上 10:41

## 近期文章

* [GPT-6.3 Astra 在视频创作和 3D 建模方面是一头猛兽](/2026/Dec/13/astra-is-a-beast/) - 2026 年 12 月 13 日
* [dbshare.town 通过 AT Protocol 和 Bluesky 发布 SQLite 数据库](/2026/Dec/9/dbshare-town/) - 2026 年 12 月 9 日
* [一个通过 Cohere Transcribe 2 运行实时转录的网页应用](/2026/Dec/7/transcribe-2/) - 2026 年 12 月 7 日
* [Lenny 的播客：编程已被解决——现在我们该做什么？](/2026/Nov/29/lennys-podcast/) - 2026 年 11 月 29 日

这是 Simon Willison 的一篇**短文（beat）**，发布于 [2026 年 12 月 14 日](/2026/Dec/14/)。

[sqlite-utils
242](/tags/sqlite-utils/)
[带注释的发布说明
66](/tags/annotated-release-notes/)

### 每月简报

赞助我 **每月 10 美元**，即可获得一份精选的每月最重要 LLM 进展的邮件摘要。

付钱让我少给你发点！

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
