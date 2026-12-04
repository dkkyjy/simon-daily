# 在 Datasette 中创建表格和输入数据（Datasette 节日倒数第 3 天）

        **日期：** 2026-12-03 23:59 UTC
        **链接：** https://simonwillison.net/2026/Dec/3/creating-tables-and-data-entry/
        **标签：** youtube, datasette

        ---

        > *Feed 摘要：在 Datasette 中创建表格和输入数据（Datasette 节日倒数第 3 天）
今天的视频涵盖在 Datasette 中创建表格、插入和更新数据、修改表格，以及设置外键和一对多*

# [Simon Willison 的博客](/)

[新闻通讯](/newsletters/)

**赞助商：** Greptile — 使用 Greptile 的新 PR 收件箱更快地审查代码。它将理解变更和合并所需的一切都放在一个屏幕上。[免费试用](https://10xn.link/sw-greptile)

2026 年 12 月 3 日 - 链接博客

**[在 Datasette 中创建表格和输入数据（Datasette 节日倒数第 3 天）](https://www.youtube.com/watch?v=i3dfR7xm3iI)**。今天的视频涵盖在 Datasette 中创建表格、插入和更新数据、修改表格，以及设置外键和一对多关系。它还展示了为新表格设置"标签列"的新功能（[在 Datasette 1.0a47 中添加](https://docs.datasette.io/en/latest/changelog.html#label-templates-and-setting-a-table-s-label-column)），这样当该表格包含在关系中时，Datasette 就知道使用哪些列来总结它。

在这个视频中，我使用了这个 `uvx` 命令来启动 Datasette，无需先安装它：

```
uvx --pre datasette sightings.db --create --root
```

`--pre` 让我获得最新的 Datasette alpha 版本，`--create` 如果 `sightings.db` 数据库尚不存在则创建它，而 `--root` 选项给我一个可以在终端中使用的 URL，用于以 root 身份登录，确保我有创建和修改表格以及插入数据所需的权限。

发布于 [2026 年 12 月 3 日](/2026/Dec/3/) 晚上 11:59

## 最近文章

* [Lenny's Podcast：编程已解决——现在怎么办？](/2026/Nov/29/lennys-podcast/) - 2026 年 11 月 29 日
* [代码驱动的 AI 插图比专用图像模型的图像更有用](/2026/Nov/28/code-driven-ai-illustrations/) - 2026 年 11 月 28 日
* [十二个月内的三个 LLM 拐点](/2026/Nov/24/llm-inflection-points/) - 2026 年 11 月 24 日
* [Ladybird 的首个 alpha 版本发布](/2026/Nov/23/ladybird/) - 2026 年 11 月 23 日

这是 Simon Willison 的一篇**链接帖子**，发布于 [2026 年 12 月 3 日](/2026/Dec/3/)。

[youtube
70](/tags/youtube/)
[datasette
1,589](/tags/datasette/)

### 月度简报

每月赞助我 **10 美元**，即可获得一份精心策划的邮件摘要，汇总当月最重要的 LLM 发展动态。

付钱让我少给你发点！

[赞助并订阅](https://github.com/sponsors/simonw/)

* [披露声明](/about/#disclosures)
* [网站说明](/about/#about-site)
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
