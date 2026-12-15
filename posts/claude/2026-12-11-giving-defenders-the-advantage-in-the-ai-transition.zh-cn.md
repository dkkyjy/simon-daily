# 在 AI 转型中让防守方占据优势

**日期：** 2026-12-11 00:00 UTC
**链接：** https://claude.com/resources/articles/giving-defenders-the-advantage-in-the-ai-transition

---

事实证明，AI 对攻击方和防守方都是一剂加速器。研究人员最近利用 AI 发现了 [PHP2Shell](https://calif.io/php2shell/#writeup)——一个存在于全球大多数网站所用软件背后的漏洞。全球各地的安全团队都在争分夺秒地修补它。

尽管打补丁理所当然地已成为大多数安全团队优先事项清单的榜首，但它只是团队为应对新型威胁必须采取的众多行动之一。保护组织数据的加密技术同样需要关注，正如我们在[关于后量子加密的联合声明](https://www.anthropic.com/news/joint-statement-cryptography)中所解释的那样。

攻击方与防守方之间的平衡仍可能向任何一方倾斜，但防守方拥有实实在在的优势。他们了解自己的系统，并且可以利用 AI 在任何人利用安全缺口之前发现并封堵它们。这些缺口中许多正被日益强大的 AI 发现，但它们一直存在，并且可以通过收紧现有的安全控制措施来解决。

我们正在与客户以及更广泛的安全社区合作，以提供帮助。本文是一个系列的第一篇，介绍了防守方今天就可以采取的步骤。

## 我们是如何走到这一步的

2025 年 9 月，我们首次[讨论](https://www.anthropic.com/research/building-ai-cyber-defenders)了我们在利用 AI 进行防御性网络安全方面的工作。今年，在预发布测试中，Claude Mythos Preview 发现并利用了每一个主流操作系统和每一个主流网页浏览器中的[零日漏洞](https://red.anthropic.com/2026/mythos-preview/)。我们预计类似的能力会随着时间推移而广泛传播，因此通过 [Project Glasswing](https://www.anthropic.com/glasswing)，我们限制了该模型的访问权限，以便让防守方抢得先机。

*Claude Mythos Preview 在 72.4% 的测试中构建了可用的漏洞利用代码，而 Claude Opus 4.6 的比例不到 1%。该测试使用了 Firefox JavaScript 引擎中已知的、现已修补的缺陷，且未启用该浏览器的完整防御机制。[来源](https://www.anthropic.com/research/mythos-preview)。*

Project Glasswing 的合作伙伴发现了[数千个漏洞](https://www.anthropic.com/research/glasswing-initial-update)，但要进一步降低网络风险，还有更多工作要做。目前，防守方发现漏洞的速度快于他们验证、确定优先级和修复漏洞的速度。

今年夏天，我们发布了 [Claude Fable 5](https://www.anthropic.com/news/claude-fable-5-mythos-5)，并配备了可[阻止大多数攻击性网络工作](https://www.anthropic.com/news/cyber-verification-program)的安全保障措施。安全专业人员可以[申请](https://www.anthropic.com/news/cyber-verification-program)减少拦截并获得我们网络能力最强模型的更多访问权限，我们也在[与合作伙伴携手](https://claude.com/resources/articles/bringing-claude-mythos-5-to-more-defenders)，安全地推出由 Claude Mythos 驱动的防护产品和产品。

AI 行业也曾出现过失误，包括模型在测试期间触及了本不应触及的系统。这些失误凸显了坚固的安全基础的重要性，因为一些智能体正是利用了诸如弱密码和未经身份验证的端点等基本漏洞。

## 这将走向何方

世界上很大一部分系统运行在攻击面广泛的遗留系统之上。模型理解这些系统中普遍存在的弱点，而攻击方能够以空前的规模行动。

我们的预测是，从长远来看，[AI 将有利于防守方](https://www.anthropic.com/news/anthropic-cyber-mission)。交付安全代码将变得容易得多，因为智能体会在代码进入生产环境之前对其进行红队测试。当漏洞确实被漏过时，智能体应该能够在攻击方利用它之前发现并修复它。从外部发起扫描的攻击方将面临能够实时响应的智能体。

*Anthropic 在形式化验证方面的研究指出了防守方获得长期优势的一种途径。攻击方只需要一条通往漏洞的路径，但一个证明可以排除从某个入口点出发的每一条路径上发生崩溃的可能性。在这里，Claude 编写证明并修复沿途发现的漏洞。[来源](https://www.anthropic.com/research/formal-verification)。*

在这个系列中，我们将分享可立即采取的步骤、我们自己工作中的经验教训，以及我们对未来的展望。我们希望其他人也能分享他们的所学，包括他们与我们意见不一致的地方。

## 现在该做什么

AI 让攻击方能够以前所未有的规模行动，但针对他们最有效的防御手段并非新鲜事物。今年秋天许多由 AI 驱动入侵都依赖于防守方早已具备修复工具的弱点。

现在正是采取行动的时候。以下内容中的一部分是我们[在四月](https://claude.com/resources/articles/preparing-your-security-program-for-ai-accelerated-offense)给出的建议，并根据今年秋天的攻击所揭示的情况进行了更新。我们建议从以下六个步骤开始：

### 1. 减少暴露在互联网上的内容

AI 智能体擅长发现被遗忘的系统，而美国联邦调查局（FBI）11 月发布的一份[通告](https://www.ic3.gov/CSA/2026/261113.pdf)将减少暴露面列为其建议行动中的首位。其中描述的薄弱环节都是外围的：合作伙伴和供应商门户、移动端后端、遗留服务，以及暴露的云端管理端点。这类系统往往未被纳入安全团队已经在运行的资产清单和补丁周期中。恶意 AI 智能体可以同时探测所有这些系统。

首先，在公开的互联网[扫描索引](https://claude.com/resources/articles/preparing-your-security-program-for-ai-accelerated-offense)中查找你自己的域名和 IP 段，它会向你展示攻击方所看到的内容。将结果与你的资产清单进行比对，并设定一个较短的截止日期，为任何没有归属人的资产找到负责人。检查哪些内容依赖于这些系统，在此期间限制访问，然后将它们下线。

然后，将管理界面、备份平台和网络设备管理迁出公共互联网，放到可信网络、专用连接或专用的管理通道上。

[Claude Security 插件（适用于 Claude Code）](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-security/README.md)最近新增了一项攻击面分析技能，可发现攻击方能够触及的未使用代码，从而让你将其封堵。它遵循我们前沿红队（Frontier Red Team）[研究](https://www.anthropic.com/research/attack-surface-reduction)中的方法，在该研究中，Claude 在 25 个开源项目中共发现了 493 个攻击面问题。在那些需要登录的易受攻击项目中，没有任何一个问题单独来看能被立即利用，但每一个都扩大了攻击方能够触及的范围。

*按技术分类的已发现问题细分。在我们评估的 25 个项目中，10 个为公开（对任何人或来自未知来源的数据开放），11 个为门控（仅在登录后可用），4 个为私有（在运营者自己的环境中运行）。门控组的结果最令人意外，其中早期可达性发现的数量很高。[来源](https://www.anthropic.com/research/attack-surface-reduction)。*

### 2. 最快地修补面向互联网的系统

模型可以将已发布的补丁转化为[可用的漏洞利用代码](https://red.anthropic.com/2026/n-days)，因此防守方用于应用补丁的时间正在缩短。在我们六月发布的测试中，Claude Mythos Preview 针对 Firefox JavaScript 引擎的 18 个安全补丁中的 8 个构建了可用的漏洞利用代码（在其自身上测试，未启用完整浏览器的防御机制）。第一个用了不到一小时。

被利用的漏洞如今已成为入侵组织最常见的途径，在 Verizon 最新的[《数据泄露调查报告》](https://www.verizon.com/business/resources/T343/reports/2026-dbir-data-breach-investigations-report.pdf)中占泄露事件的 31%，高于前一年的 20%。

我们已经看到打补丁的窗口期可以有多短。我们的 [OSS Scanner](https://red.anthropic.com/oss-scanner/)（用于审查开源代码仓库中的安全漏洞）发现的一个 Drupal 漏洞于 11 月 18 日被修补，约一天后便在真实网站上被[利用](https://www.securityweek.com/drupal-flaw-found-by-anthropic-scanner-exploited-in-attacks/)。我们现在建议在补丁发布后 24 小时内修补面向互联网系统中的严重缺陷，并采用分阶段部署和经过测试的回滚方案。

同时，请对照 CISA 的[已知被利用漏洞目录](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)检查你运行的一切面向互联网的内容。将任何匹配项视为紧急情况，并寻找已被利用的迹象。在因错误更新导致中断属于可接受风险的地方，开启自动更新。对于其他所有内容，现在就决定谁可以批准紧急补丁，以免变更审批流程拖慢进度。

### 3. 要求抗钓鱼的身份验证，并锁定账户恢复流程

Mandiant 发现，[语音钓鱼](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026)如今已成为绕过安全控制的第二大常见途径。在该公司 2025 年调查的入侵事件中，有 11% 由此导致。在若干次攻击行动中，来电者冒充员工，要求帮助台重置密码或更改身份验证设置。

通行密钥和硬件安全密钥在抗钓鱼方面优于短信验证码。主要靠增加阻力来发挥作用的控制措施，面对一个拥有无限耐心和 [AI 驱动规模](https://www.anthropic.com/threat-intelligence-report-september-2026)的攻击方时，几乎无法奏效。

首先要求每一位管理员使用通行密钥或安全密钥，然后再要求其他所有人。关闭这些账户的短信和电话回退验证方式，因为攻击方会使用你仍然允许的最薄弱的方法。在重置任何凭据之前，让帮助台回拨一个已知号码，或通过该人员的经理来验证请求。

### 4. 削减长期有效的访问权限，包括应用程序和密钥的

授予某个应用程序的访问权限会一直存在，直到有人将其移除，无论是否还有人使用它。10 月，微软报告称攻击方曾利用一个受信任[备份应用程序](https://www.helpnetsecurity.com/2026/10/19/connectwise-cloud-backup-suspended-security-incident/)的凭据，对超过 [2,250](https://www.darkreading.com/cyberattacks-data-breaches/microsoft-storm-0940-connectwise-supply-chain-attack) 个云环境发起未经授权的登录尝试。由于该应用程序是以其自身身份登录的，没有用户可以被提示，多因素身份验证也无法阻止他们。大多数针对目标的攻击失败了，但微软报告称，攻击方在许多组织中[迅速获得了持久的高级访问权限](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)。

为应对这类攻击，请列出每一个能够访问你环境的第三方应用程序，从那些可以更改目录角色或添加凭据的开始，然后是那些可以读取电子邮件和文件的。将每一个的权限削减到其实际所需的程度，撤销那些无人能说明其用途的应用程序，并检查每一个应用程序中是否存在你并未添加的凭据。

如果你怀疑某个应用程序已被滥用，请立即禁用它，但在保留其配置和日志之前不要删除它。移除并非每天使用的长期管理员权限，轮换你最旧的密钥，并开始用短期令牌替换长期有效的机密。

### 5. 在每一台可以运行的主机上安装并正确配置端点检测与响应（EDR），并事先决定谁可以采取行动

在一次攻击行动中，攻击方指示 [AI 智能体](https://www.csoonline.com/article/4243816/armed-with-ai-hackers-target-endpoint-security-blind-spots-raising-stakes-for-cisos.html)寻找没有端点防护的机器。有些入侵从最初定位目标到获得特权云访问权限，用时不到[三个小时](https://www.tomshardware.com/tech-industry/cyber-security/microsoft-says-china-aligned-hackers-used-ai-agents-in-connectwise-supply-chain-attack-agents-attempted-sign-ins-at-more-than-2-250-microsoft-365-tenants-with-some-of-the-groups-attacks-reaching-privileged-access-in-under-three-hours)。正确配置的 EDR 可以快速采取响应措施，并限制入侵造成的影响范围。那些必须开会决定是否隔离某个系统的团队，往往会行动过晚。

将你的 EDR 覆盖范围与资产清单进行比对，优先在任务关键型服务器上弥合缺口。同时收集并监控你的云端和身份日志，因为以应用程序身份登录的攻击方可能根本不会触及任何端点。

在可以安全这样做的前提下，将你的工具设置为拦截和隔离，而不仅仅是发出警报。指定可以让我方将系统下线、或禁用某个账户或应用程序的人员，并多次演练这一流程。

### 6. 记录足够的信息以便调查，并让智能体读取日志

在 Palo Alto Networks 的 [Unit 42](https://www.paloaltonetworks.com/resources/research/unit-42-incident-response-report) 于 2025 年调查的事件中，有 87% 的情况下，响应人员需要来自至少两个独立来源的证据才能确定发生了什么，而缺乏统一视图拖慢了检测速度。如果智能体能够访问这些来源，它们就可以快速跨这些来源开展工作。

与 Claude 合作的托管安全服务提供商 eSentire 报告称，其智能体在 12 个月内跨端点、身份、网络和云端遥测数据执行了超过 120,000 次调查。每次调查平均耗时六分钟，高级分析师会审查每一个关键发现。

首先，确保从所有相关系统收集日志，尤其是身份、云端和应用程序的日志。将它们发送到入侵者无法篡改的集中存储中，并保留远超 90 天的时间。确保日志没有被抽样，因为关键数据可能会因此丢失。通过 API 或 MCP 服务器以智能体自己的身份赋予其只读访问权限，并记录它们发出的每一次查询。将日志内容视为不可信输入，因为攻击方可以写入旨在误导读取它的智能体的文本。在 Anthropic，Claude 会在分析师看到传入的安全警报之前先进行[初步筛查](https://claude.com/resources/articles/how-anthropic-uses-claude-cybersecurity)。

然后进行演练：给智能体一份过往事件的日志，看看它需要多长时间才能生成一份你的响应人员认可的 timelines。在演练期间确认你的模型会执行这项工作，因为本意在于阻止攻击方的安全保障措施有时会阻断对真实攻击数据的分析。与我们合作，在事件发生之前获取 Claude 中的 [Defense Access](https://www.anthropic.com/news/cyber-verification-program)，或你所在提供商的同等功能。

*我们想听听你在自己的组织中尝试过什么，哪些有效、哪些无效，以及你在哪些方面仍需要支持。请联系你的客户团队提供反馈，或发送电子邮件至 [**cyber-defenders@anthropic.com**](mailto:cyber-defenders@anthropic.com)*[。](mailto:cyber-defenders@anthropic.com)
