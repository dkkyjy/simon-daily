# dbshare.town 通过 AT Protocol 和 Bluesky 发布 SQLite 数据库

**日期：** 2026-12-09 04:01 UTC
**链接：** https://simonwillison.net/2026/Dec/9/dbshare-town/
**标签：** sqlite, datasette-lite, alex-garcia, cors, bluesky

---

> *信息流摘要：Alex Garcia 开发的 dbshare.town 是一个简洁的新平台，可在 Bluesky 的 AT Protocol 分布式社交网络之上分享 SQLite 数据库。AT Protocol 主要用于社交媒体的帖子、图片和视*

# [Simon Willison 的网络日志](/)

[新闻通讯](/newsletters/)

**赞助商：** Oracle —— 给你的 AI 一个每个工具都能通过 MCP 共享的第二大脑。[构建你自己的](https://fandf.co/4jjPySW)

## dbshare.town 通过 AT Protocol 和 Bluesky 发布 SQLite 数据库

2026 年 12 月 9 日

Alex Garcia 开发的 [dbshare.town](https://dbshare.town/) 是一个简洁的新平台，可在 Bluesky 的 [AT Protocol](https://atproto.com) 分布式社交网络之上分享 SQLite 数据库。AT Protocol 主要用于社交媒体的帖子、图片和视频，但其底层的 PDS（Personal Data Server，个人数据服务器）机制也可以托管其他类型的文件，而且该协议积极支持对不同格式的实验。**dbshare.town** 利用这一点将公开的 SQLite 数据库文件直接存储在你自己的 PDS 上，同时也借助新的 [Spaces 机制](https://atproto.com/guides/spaces)支持私有数据库，该机制已于 [12 月 1 日](https://atproto.com/blog/the-spaces-public-beta-is-now-live)进入公开测试阶段。

以下是我登录后看到的内容：

我分享了一份 [NYC 松鼠普查](https://github.com/mine-cetinkaya-rundel/nycsquirrels18)的副本，并将其编译成了 SQLite 数据库。你可以在[这里查看 dbshare.town 上对应的页面](https://dbshare.town/@simonwillison.net/3n46v7zz7ud2d)，但请注意实际数据存储在我的 PDS 中。如果你点击“Open in Datasette Lite”链接，你会得到一个像这样的 URL：

<https://lite.datasette.io/?url=https%3A%2F%2Fshimeji.us-east.host.bsky.network%2Fxrpc%2Fcom.atproto.sync.getBlob%3Fdid%3Ddid%253Aplc%253Akft6lu4trxowqmter2b6vg6z%26cid%3Dbafkreide26nce64d5hprjsb24o24m2ha4hsa6uuo5ejzkfbes2b6hih2py%26name%3D%2F3n46v7zz7ud2d.db>

解码后为：

`...?url=https://shimeji.us-east.host.bsky.network/xrpc/com.atproto.sync.getBlob?did=did%3Aplc%3Akft6lu4trxowqmter2b6vg6z&cid=bafkreide26nce64d5hprjsb24o24m2ha4hsa6uuo5ejzkfbes2b6hih2py&name=/3n46v7zz7ud2d.db`

这个用于从我的 PDS 检索 SQLite 数据库文件的 URL 是稳定的——`?did=` 是我的身份标识，`&cid=` 是内容哈希。我不确定 `&name=` 是做什么用的，[getBlob 的文档](https://atp.readthedocs.io/en/latest/models/com/atproto/sync/getBlob/)中并没有列出这个参数——也许它只是用来确保 URL 以 `.db` 结尾？

Bluesky 的 PDS 提供开放的 CORS 头（已由我的 [CORS fetch 测试工具](https://tools.simonwillison.net/cors-fetch#url=https%3A%2F%2Fshimeji.us-east.host.bsky.network%2Fxrpc%2Fcom.atproto.sync.getBlob%3Fdid%3Ddid%253Aplc%253Akft6lu4trxowqmter2b6vg6z%26cid%3Dbafkreide26nce64d5hprjsb24o24m2ha4hsa6uuo5ejzkfbes2b6hih2py%26name%3D%2F3n46v7zz7ud2d.db)确认），这意味着像 [Datasette Lite](https://simonwillison.net/2026/Nov/17/datasette-lite/) 这样的客户端 Web 应用可以直接访问托管在那里的文件。

#### 将文件托管外包给他人

为他人托管文件是一项有风险的业务，尤其是作为一个免费的、由志愿者运营的服务。[一份面向 Mastodon 实例运营者的潜在责任陷阱指南](https://denise.dreamwidth.org/91757.html "一份面向 Mastodon 实例运营者的潜在责任陷阱指南")是对其中一些挑战的 handy 描述。

在 PDS 中托管文件的一个巧妙之处在于，处理内容审核和 DMCA 下架通知的复杂性和责任被外包给了用户自己选择的提供商。

像 `dbshare.town` 这样的应用作为工具和聚合器运作，但本身并不负责托管内容。这使得更多的人可以构建有趣的文件存储和共享应用，而无需在启动服务之前先聘请律师！

#### 关于工作原理的更多说明

你使用自己的 AT Protocol handle（我的是 `simonwillison.net`）登录 `dbshare.town`——这会将你重定向到你的主机（很可能是 Bluesky 本身），并显示以下授权对话框：

请注意，它请求的是对 **town.dbshare.vault** 的 Spaces 访问权限。

如果你查看 [dbshare.town/client-metadata.json](https://dbshare.town/client-metadata.json) 文件，可以看到它请求的编码后的 scopes，此处经过美化打印：

```
atproto
repo:town.dbshare.database
repo:town.dbshare.like
repo:town.dbshare.profile
blob:application/x-sqlite3
blob:image/*
space:town.dbshare.vault
  ?collection=town.dbshare.database
  &action=read_self
  &action=create
  &action=update
  &action=delete
  &manage=create
```

这些 `repo:town.dbshare.` scopes 定义了用户仓库中的 collections（一个“内容寻址的 Merkle 树”，[顺便提一下](https://atproto.com/specs/repository)），应用程序将能够向其中写入。这就是你公开共享的数据库存储的位置——在你自己的 PDS 上，而不是在 `dbshare.town` 服务上。

`blob:` scopes 定义了该应用可以上传的文件类型——这里是 SQLite 数据库文件和任何类型的图片。

`space:town.dbshare.vault` 这一部分[在此处有文档说明](https://github.com/bluesky-social/proposals/tree/main/0016-permissioned-data#oauth-scopes)。一个 space 本质上是你的 PDS 内的一个命名空间，你可以控制对其的访问权限，因此它默认是私有的，但特定的 AT Protocol 用户（或用户组）可以被授予访问权限。

#### 支持 CORS 的文件上传

我通过 `dbshare.town` 的 UI 上传了一个新文件，并使用“copy as curl”抓取了我的浏览器发出的请求。上传的数据通过 `com.atproto.repo.uploadBlob` 方法直接发送到我的 PDS：

```
curl 'https://shimeji.us-east.host.bsky.network/xrpc/com.atproto.repo.uploadBlob' \
  -X 'POST' \
  -H 'Content-Type: application/x-sqlite3' \
  -H 'Accept: */*' \
  -H 'Authorization: DPoP eyJ0e...' \
  -H 'Sec-Fetch-Site: cross-site' \
  -H 'Sec-Fetch-Mode: cors' \
  -H 'Origin: https://dbshare.town' \
  -H 'Content-Length: 835584' \
  -H 'DPoP: eyJhb...' \
  -H 'Priority: u=3, i' \
  -H 'atproto-accept-labelers: did:plc:ar7c4by46qjdydhdevvrndac;redact' \
  --data-raw $'SQLite format 3\x00\x10\x00...'
```

能够使用 Bluesky / AT Protocol 登录任何 Web 应用，然后让该应用将文件上传直接推送到你的 PDS（通过支持 CORS 的 API，因此应用无需代理文件上传），感觉是一项非常有用的能力。

发布于 [2026 年 12 月 9 日](/2026/Dec/9/) 上午 4:01 · 在 [Mastodon](https://fedi.simonwillison.net/@simon)、[Bluesky](https://bsky.app/profile/simonwillison.net)、[Twitter](https://twitter.com/simonw) 上关注我，或[订阅我的新闻通讯](https://simonwillison.net/about/#subscribe)

## 更多近期文章

* [一个通过 Cohere Transcribe 2 运行实时转录的 Web 应用](/2026/Dec/7/transcribe-2/) - 2026 年 12 月 7 日
* [Lenny's Podcast：编程已被解决——那我们该做什么？](/2026/Nov/29/lennys-podcast/) - 2026 年 11 月 29 日
* [代码驱动的 AI 插图比专用图像模型生成的图像更有用](/2026/Nov/28/code-driven-ai-illustrations/) - 2026 年 11 月 28 日
* [十二个月内的三个 LLM 拐点](/2026/Nov/24/llm-inflection-points/) - 2026 年 11 月 24 日

这是 Simon Willison 撰写的 **dbshare.town 通过 AT Protocol 和 Bluesky 发布 SQLite 数据库**，发布于 [2026 年 12 月 9 日](/2026/Dec/9/)。

[sqlite
888](/tags/sqlite/)
[datasette-lite
31](/tags/datasette-lite/)
[alex-garcia
35](/tags/alex-garcia/)
[cors
32](/tags/cors/)
[bluesky
21](/tags/bluesky/)

**上一篇：** [一个通过 Cohere Transcribe 2 运行实时转录的 Web 应用](/2026/Dec/7/transcribe-2/)

### 每月简报

赞助我 **每月 10 美元**，即可获得一份精选的每月最重要 LLM 进展的邮件摘要。

付费让我给你发送更少的内容！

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
