# 让智能体在等待工具时继续工作

**日期：** 2026-12-09 00:00 UTC
**链接：** https://claude.com/resources/articles/async-tools

---

今天我们推出异步工具（async tools），现已在 Messages API 中正式可用。异步工具同样可用于 Claude Managed Agents，该产品目前处于公开测试阶段。借助异步工具，等待某一个工具不再会阻塞任务的其余部分，因此 Claude 可以在构建或测试运行完成的同时继续工作。

## 异步工具的工作方式

在没有异步工具的情况下，Claude 会等待每一次工具调用的结果返回后才继续。使用异步工具后，你的应用可以告知 Claude 某个结果稍后返回，这样 Claude 就能先去处理其他工作。举例来说，假设你让 Claude 运行一个耗时 20 分钟的测试套件，并撰写与之无关的发布说明。Claude 不必等待测试结束，而是可以在测试运行期间先撰写发布说明。

[](https://assets.claude.com/280fc0d51e0cb21b8040eb32e9803ae7a3a76bda.mp4)

你的应用告知 Claude 测试仍在运行中，Claude 便转而处理发布说明。当测试完成后，你的应用发送结果，Claude 就可以着手排查任何失败项。

运行测试、分析大型数据集以及跨大量文档搜索，都是异步工具的良好应用场景，前提是 Claude 在工具调用运行期间还有其他工作可做。你可以保留现有的工具定义，并逐次调用地决定哪些结果稍后返回。

在 Claude Managed Agents 中，只需在创建会话时启用异步工具，Claude 及其子智能体就能在工具运行期间继续工作。在此期间，Claude 也可以回应你的消息。

## 开始使用

异步工具可在 Claude Opus 4.8 及更新的模型上使用。你可以在 Messages API 以及 Claude Managed Agents 中使用异步工具，适用平台包括 Claude Platform、AWS 上的 Claude Platform，以及 Google Cloud 上的 Claude Models（由 Anthropic 管理）。在 Amazon Bedrock、Google Cloud 上的 Claude Models（由 Google 管理）以及 Microsoft Foundry 上，异步工具仅在 Messages API 中可用。

如需为智能体添加异步工具，请[阅读文档](https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools)。
