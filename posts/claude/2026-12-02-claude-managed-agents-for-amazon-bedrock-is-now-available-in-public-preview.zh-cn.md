# Claude 托管代理现已在 Amazon Bedrock 上公开预览

**日期：** 2026-12-02 00:00 UTC
**链接：** https://claude.com/resources/articles/claude-managed-agents-for-amazon-bedrock

---

Claude 托管代理现已在 Amazon Bedrock 上公开预览。Bedrock 客户可以使用 AWS 管理的架构和数据处理来构建自主代理。

此次发布为 AWS 客户提供了另一种使用 Claude 托管代理构建应用的方式，与 [AWS 上的 Claude 平台（在新标签页中打开）](https://platform.claude.com/docs/en/build-with-claude/claude-platform-on-aws) 并行使用。

## 在 Amazon Bedrock 上使用 Claude 构建代理

[Claude 托管代理（在新标签页中打开）](https://claude.com/resources/articles/claude-managed-agents) 是一套可组合的 API，用于大规模构建和部署代理，提供运行长时间运行代理所需的基础架构、安全控制和支持。该支持针对 Claude 进行了优化，因此工具调用、上下文处理和重试与模型的行为相匹配。Amazon Bedrock 上的团队现在可以在他们已经使用的基础架构和治理下使用 Claude 托管代理进行构建。

### Bedrock 治理

AWS 运营 Amazon Bedrock 上的 Claude 托管代理。您的提示、输出、代理内存和会话历史都保留在 AWS 内，而代理用来运行代码的工具和环境则保留在您自己的 AWS 账户中。安全和合规团队可以通过他们常规的 Bedrock 审查和策略来治理代理。包括静态加密、IAM 策略和 CloudTrail。

### AWS 基础架构

Amazon Bedrock 上的 Claude 托管代理继承了您的团队今天构建应用所使用的相同 AWS 原语，使他们能够将代理添加到现有工作流程中：

* 代理工具在您自己的 AWS 账户中的 AgentCore Runtime 沙箱中运行，每个会话一个容器。
* 代理可以使用从您的 Amazon S3 桶挂载的文件，并通过 AgentCore Gateway 访问 MCP 工具和内部系统，该网关持有凭据并应用您定义的 IAM 角色。

## Amazon Bedrock 上 Claude 托管代理的使用方式

Claude 托管代理非常适合跨越多个系统的长时间运行的复杂工作。

开发人员可以构建代理来：

* 用新语言重写代码库、重构逻辑或替换过时的 API 以现代化遗留系统。
* 管理事件、修补漏洞并编写检测规则以防范威胁。
* 运行实验、分析结果并迭代直到达到目标以加速研究。
* 收集证据、测试控制并在运行审计时报告需要修复的内容。

虽然 Amazon Bedrock 上的 Claude 托管代理可以为任何行业服务，但公共部门的团队特别会发现它在将代理用于准备福利案件以供员工审查、文档处理或 IT 现代化等任务方面非常有效，所有这些都在他们已经运行的 AWS 安全控制下进行。

早期访问客户包括 Above Security、Ripple、野村综合研究所和 KnowBe4，他们一直在为复杂、长时间运行的工作构建和测试代理，包括具有审批步骤的任务。
