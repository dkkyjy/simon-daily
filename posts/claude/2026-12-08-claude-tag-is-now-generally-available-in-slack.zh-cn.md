# Claude Tag 现已在 Slack 中全面可用

**日期：** 2026-12-08 00:00 UTC
**链接：** https://claude.com/resources/articles/claude-tag-generally-available-in-slack

---

Claude Tag 现已在 Slack 中全面可用，你可以在对话串中 @**Claude**，把任务交给它，就在团队日常交流的地方进行。

当你把 Claude 邀请到某个频道时，它能够理解对话和对话串，因此可以直接加入或接手工作，无需任何人向它解释更大的背景。Claude 会像团队中的另一名成员一样参与，并随着新消息的到来不断调整，因此你的团队可以共同引导它，它也能接上某位同事中断的地方继续推进。

今天，来自 100 多个国家的 20,000 多家机构每周都在使用 Claude Tag，而自六月首次 [beta 版发布（在新标签页中打开）](https://www.anthropic.com/news/introducing-claude-tag)以来，我们又新增了多项功能和管理控制。用户可以让自己[个人连接器（在新标签页中打开）](https://claude.com/docs/claude-tag/concepts/personal-connectors)为个人请求供 Claude 使用，也可以将它添加到群组私信中。管理员现在可以在 [Slack Connect 频道（在新标签页中打开）](https://claude.com/changelog/claude-tag-slack-connect)中启用 Claude Tag。在 Enterprise 版上，管理员还可以获得委派管理权限，以及处于 beta 阶段的 [Claude Tag API（在新标签页中打开）](https://claude.com/changelog/claude-tag-api)，用于管理 Claude Tag 及其访问权限。

## 团队能在对话串中完成什么

Claude 会根据频道的近期消息、它的记忆以及团队给它的指令来决定何时介入。它会为每个频道记录笔记，成员可以对其进行纠正，因此随着时间推移，它会积累关于你们团队如何工作的上下文，并据此决定是否[在未被打标时加入（在新标签页中打开）](https://claude.com/changelog/claude-tag-reads-the-channel)。若要关闭该功能，请将频道设置为「仅在 @提及时」。

只需通过与它交谈来给出具体指令，Claude 就能承担更多契合你所在组织的行为和角色。连接了 GitHub 的工程团队可以报告一个 bug 并[获得一份草稿拉取请求（在新标签页中打开）](https://claude.com/resources/articles/claude-tag-guide-for-startups)。连接了 Snowflake 这样的数据仓库后，频道中的任何人都可以用自然语言提出数据问题，并[获得一条查询和一个图表（在新标签页中打开）](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions)，正如我们自己团队的做法。

许多团队已将 Claude 设置为应对值班告警、bug 报告和支持请求的分类处理与调查的第一响应者。在其事件调查中，约有五分之四是在没有人打标它的情況下开始的。

一旦你[将它设置为监控你的告警（在新标签页中打开）](https://claude.com/docs/claude-tag/admins/setup-oncall)，Claude 就能用你连接的工具展开调查，而当它接手一条告警时，通常会在不到一分钟内回复。

“我们的团队正在使用 Claude Tag，从 Slack 中的一条生产环境告警出发，完成调查、拉取请求、人工审查，并最终解决问题，”Carvana 工程与分析高级副总裁 Alex Devkar 表示。该零售科学频道的告警量[下降了 56%（在新标签页中打开）](https://claude.com/customers/carvana)，因为 Claude 帮助团队处理反复出现的根本原因，而不是一次又一次地清除同样的告警。

当 Anthropic 自己某个新服务上约 44 项测试停止运行时，Claude [将其追溯到当天早上被开启的一个功能开关（在新标签页中打开）](https://claude.com/resources/articles/ai-ci-cd-on-call)，并在团队回滚该开关后确认错误率已恢复到基线水平。

## 在可控、可视的前提下推广部署

Claude 本身起初对你的外部系统没有任何访问权限，由管理员选择每个频道共享他们添加的各个连接器。在连接器标签页中为某项服务保存的第一组凭据会应用于整个 Slack。每位成员也可以连接自己的账户，比如日历、云盘或 CRM，让 Claude 能为他们做更多事情。可以将会话设置为在[其自有服务账户（在新标签页中打开）](https://claude.com/resources/articles/agent-identity-access-model)下的频道中工作，这些账户会显示在每个工具的审计日志中，而它使用某位成员自有连接器所做的任何事情都会记录在该成员名下。

由 Anthropic 托管的频道会话在沙箱中运行，管理员添加的凭据不会被放入其中。默认情况下，Claude 可以搜索它未加入的公开频道。所有者可以限制这种搜索权限，而搜索不包含私有频道。

在配对的工作区中，任何人都可以打标 Claude，直到所有者[对其进行限制（在新标签页中打开）](https://claude.com/docs/claude-tag/admins/restrict-access)；而在访客频道和 Slack Connect 频道中，它保持关闭状态，直到管理员将其开启。频道中的权限检查器还可以标记或阻止 Claude 即将执行的操作。

将 Claude 添加到 Slack 无需按席位付费，而在频道和群组私信中的工作则按用量计费，并受可用的[支出限额（在新标签页中打开）](https://claude.ai/admin-settings/usage/claude-tag)约束。来自已连接账户的一对一私信则计入该用户的席位，不在这些限额之内。

## 开始使用

Claude Tag 可在 Team 和 Enterprise 方案上使用。所有者通过配对你的工作区并设置支出限额来[设置并启用 Claude Tag（在新标签页中打开）](https://claude.ai/admin-settings/claude-tag)。Team 方案需先购买用量额度。

对于采用零数据保留、客户管理加密密钥，或为 Claude Code 和 Cowork 配置了 HIPAA 的机构，Claude Tag 不可用，且它不支持数据驻留。它不在 BAA 覆盖范围内，因此仅适用于不涉及受保护健康信息的工作。[帮助中心（在新标签页中打开）](https://support.claude.com/en/articles/15594475-what-is-claude-tag)和[安全与数据文档（在新标签页中打开）](https://claude.com/docs/claude-tag/concepts/security-and-data)涵盖了相关细节。

从一个繁忙的分类处理或值班频道开始：把 Claude 添加到那里，并在下一个请求上打标它。
