# sqlite-utils 4.3

**日期：** 2026-12-10 23:17 UTC
**链接：** https://simonwillison.net/2026/Dec/10/sqlite-utils/
**标签：** sqlite-utils, schema-migrations, sqlite

---

> *信息流摘要：发布：sqlite-utils 4.3
        正如本月越来越常见的情况一样，录制一期关于 sqlite-utils 中迁移的降临历视频，激励我为其添加了一项新功能：你现在可以创建并更*

# [Simon Willison 的网络日志](/)

[新闻通讯](/newsletters/)

**赞助商：** Oracle —— 给你的 AI 一个每个工具都能通过 MCP 共享的第二大脑。[构建你的](https://fandf.co/4jjPySW)

2026 年 12 月 10 日

[发布](/elsewhere/release/)
[sqlite-utils 4.3](https://github.com/simonw/sqlite-utils/releases/tag/4.3)
—— 用于操作 SQLite 数据库的 Python CLI 工具和库

正如本月越来越常见的情况一样，录制一期关于 `sqlite-utils` 中迁移的[降临历视频](https://simonwillison.net/2026/Dec/10/sqlite-utils-migrations/)，激励我为其添加了一项新功能：你现在可以[使用 CLI](https://sqlite-utils.datasette.io/en/latest/migrations.html#creating-migrations-from-the-cli) 创建和更新迁移文件。示例如下：

```
sqlite-utils create-table creatures.db \
  creatures id integer name text --pk id -R
sqlite-utils add-column creatures.db \
  creatures weight float --record
```

`-R` 是 `--record` 的缩写——在两种情况下，它都表示不将指定的更改应用到数据库，而是将该更改写入一个 `migrations.py` 文件。

构建好该文件后，你可以像这样将迁移应用到数据库：

```
sqlite-utils migrate creatures.db
```

发表于 [2026 年 12 月 10 日](/2026/Dec/10/) 晚上 11:17

## 最新文章

* [dbshare.town 通过 AT Protocol 和 Bluesky 发布 SQLite 数据库](/2026/Dec/9/dbshare-town/) - 2026 年 12 月 9 日
* [一个通过 Cohere Transcribe 2 运行实时转录的 Web 应用](/2026/Dec/7/transcribe-2/) - 2026 年 12 月 7 日
* [Lenny's Podcast：编程已被解决——那我们该做什么？](/2026/Nov/29/lennys-podcast/) - 2026 年 11 月 29 日
* [代码驱动的 AI 插图比专用图像模型生成的图像更有用](/2026/Nov/28/code-driven-ai-illustrations/) - 2026 年 11 月 28 日

这是 Simon Willison 的一篇**博文**，发表于 [2026 年 12 月 10 日](/2026/Dec/10/)。

[schema-migrations
28](/tags/schema-migrations/)
[sqlite
890](/tags/sqlite/)
[sqlite-utils
240](/tags/sqlite-utils/)

### 每月简报

赞助我 **$10/月**，即可获得一份经过整理的邮件摘要，汇总本月最重要的 LLM 进展。

付钱让我给你发更少的内容！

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
