# datasette-graphql 3.1a0

        **日期：** 2026年12月3日 19:04 UTC
        **链接：** https://simonwillison.net/2026/Dec/3/datasette-graphql/
        **标签：** datasette, graphql

        ---

        > *Feed summary: Release: datasette-graphql 3.1a0
        此版本的 Datasette GraphQL API 端点插件最显著的特性：

GraphQL 查询现在以已登录的 actor 身份运行，因此它们可以在需要身份验证的实例和表上工作——无论 actor 是通过 cookie 还是 API token 登录的。[#97](https://github.com/simonw/datasette-graphql/issues/97)
捆绑的 GraphiQL 已从 1.5.1 升级到 4.1.2。[#106](https://github.com/simonw/datasette-graphql/pull/106)
当 Datasette 使用 base_url 运行时，GraphiQL 现在会将查询发送到正确的端点，包括在 [Datasette Lite](https://lite.datasette.io/) 中。[#106](https://github.com/simonw/datasette-graphql/pull/106)
现在需要 Datasette 1.0a47 或更高版本。

让 GraphiQL 与 Datasette Lite 配合工作是有意义的，因为这意味着我现在可以链接到不同查询的实时演示，而无需运行专用服务器。README 现在在许多地方都有这些链接，例如 [这个](https://lite.datasette.io/?install=datasette-graphql&url=https://gist.githubusercontent.com/simonw/77d1a7cdb8df33e32b5f7fcd9c31405d/raw/github.db#/graphql/github?query=%0A%7B%0A%20%20issues%20%7B%0A%20%20%20%20nodes%20%7B%0A%20%20%20%20%20%20number%0A%20%20%20%20%20%20title%0A%20%20%20%20%20%20user%20%7B%0A%20%20%20%20%20%20%20%20id%0A%20%20%20%20%20%20%20%20login%0A%20%20%20%20%20%20%7D%0A%20%20%20%20%7D%0A%20%20%7D%0A%7D%0A)。

我必须升级到 [GraphiQL 4.1.2](https://github.com/graphql/graphiql/blob/main/packages/graphiql/CHANGELOG.md#412)，但不能更高，因为 GraphiQL 5 和 6 版本将 CodeMirror 替换为 Monaco，而 Monaco 在手机上的使用体验仍然不好。

发布于 [2026年12月3日](/2026/Dec/3/) 晚上 7:04

## 最新文章

* [Lenny's Podcast: Coding is solved—now what do we do?](/2026/Nov/29/lennys-podcast/) - 2026年11月29日
* [Code-driven AI illustrations are more useful than images from dedicated image models](/2026/Nov/28/code-driven-ai-illustrations/) - 2026年11月28日
* [Three LLM inflection points in twelve months](/2026/Nov/24/llm-inflection-points/) - 2026年11月24日
* [Ladybird's first alpha release](/2026/Nov/23/ladybird/) - 2026年11月23日

这是 Simon Willison 发布的一篇 **beat**，发布于 [2026年12月3日](/2026/Dec/3/)。

[graphql
22](/tags/graphql/)
[datasette
1,589](/tags/datasette/)

### 月度简报

赞助我 **每月$10**，即可获得每月最重要的 LLM 发展精选邮件摘要。

付钱让我给你发更少的邮件！

[赞助并订阅](https://github.com/sponsors/simonw/)

* [披露](/about/#disclosures)
* [版权](/about/#about-site)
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
