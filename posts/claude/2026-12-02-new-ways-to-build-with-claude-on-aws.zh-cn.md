# 在 AWS 上使用 Claude 构建应用的新方式

**日期：** 2026-12-02 00:00 UTC
**链接：** https://claude.com/resources/articles/new-ways-to-build-with-claude-on-aws

---

本周在 re:Invent 大会上，我们宣布了两项在 AWS 上使用 Claude 构建应用的新方式：面向 Amazon Bedrock 的 Claude 托管代理（Claude Managed Agents）以及通过 AWS AI 工厂（AWS AI Factories）使用 Claude。

[面向 Amazon Bedrock 的 Claude 托管代理（在新标签页中打开）](https://claude.com/resources/articles/claude-managed-agents-for-amazon-bedrock) 让团队能够构建和运行可连续工作数小时的代理，由 AWS 运营该服务并处理数据。

[通过 AWS AI 工厂使用 Claude（在新标签页中打开）](https://claude.com/resources/articles/run-claude-on-premises-via-AWS-AI-factories) 将 Claude 模型引入客户自己的数据中心，部署在由 AWS 部署并运营的基础设施上。

## **新品：面向 Amazon Bedrock 的 Claude 托管代理**

让代理连续运行数小时通常意味着需要构建运行环境和保存其进度的方式。随着面向 Amazon Bedrock 的 Claude 托管代理（现已进入公开预览阶段）的推出，AWS 将运营同时处理这两项任务的服务。团队可以在其已有的 AWS 治理控制下使用 Claude 托管代理进行构建，包括使用 IAM 管理代理访问权限，使用 CloudTrail 记录活动。

Claude 托管代理非常适合跨多个系统运行的长时间复杂工作。例如，制造商可以构建一个代理，在其工程师审查更改的同时，将一个几十年的旧系统迁移到现代语言。金融服务公司可以使用代理在审计之前测试控制措施，并报告需要修复的问题。软件公司可以为其产品构建代理供客户使用，例如在项目管理工具中，代理可以根据项目的任务和文件起草活动简报，然后返回供审查。

## **新品：通过 AWS AI 工厂使用 Claude**

监管和主权规则要求一些组织将其最敏感的数据保留在自己的数据中心中，而 Claude 直到目前都尚未在这些环境中可用。通过 AWS AI 工厂使用 Claude，AWS 和 Anthropic 首次将 Claude 模型带到本地部署环境。

客户将能够使用 Claude Opus、Claude Sonnet 和 Claude Haiku 模型。Claude Fable 的访问权限因地区而异。通过 AWS AI 工厂，推理完全在客户自己的数据中心中运行，因此提示和输出默认保留在本地。

例如，在法规要求账户记录必须保留在自身数据中心中的国家运营的银行，可以使用 Claude 处理关键工作，例如需要跨数百万笔交易关联敏感金融活动的欺诈预防或反洗钱调查。

## **面向 AWS 客户的企业前沿保障**

当客户决定如何在 AWS 上使用 Claude 构建应用时，许多来自金融和医疗等受监管行业的客户需要在不放弃对数据存储位置或访问权限控制的同时，防止 AI 被滥用。[企业前沿保障（EFS）](https://www.anthropic.com/news/enterprise-frontier-safeguards) 与超过 100 家客户以及包括 AWS 在内的云合作伙伴共同开发，能够在保持与零数据保留（ZDR）兼容的同时，提供最先进的复杂滥用行为检测能力。使用 EFS，自动化安全监控分析直接存储在客户控制的基础设施上的数据。

EFS 目前对符合条件的客户处于公开测试阶段，也将可在 AWS AI 工厂中使用。在 Amazon Bedrock 上，AWS 运营这些保障措施。一旦客户连接其自己的 Amazon S3 存储桶，提示和响应将保留在 AWS 边界内，存储在客户控制的存储中，检测结果将发送给客户自己的团队。Anthropic 和 AWS 均不会保留客户数据。EFS 目前不涵盖 Claude 托管代理会话。

## **在 AWS 上使用 Claude 构建应用的其他方式**

许多公司根据将与 Claude 合作的人员进行选择，无论是构建产品的开发人员还是从事日常工作的员工。他们还会考虑希望由 AWS 还是 Anthropic 运营该服务。客户可以根据需求变化组合使用不同选项。

* **Amazon Bedrock 上的 Claude**：开发人员通过 AWS 自有服务使用 Claude 模型进行构建。此选项适合希望 AWS 作为其数据处理方或将推理保持在支持地区的客户，并在 AWS GovCloud（美国）中包含选定模型。
* **AWS 上的 Claude 平台**：开发人员可以访问由 Anthropic 运营的完整 Claude 平台。新功能和测试版通常与原生 Claude 平台同一天推出。
* **AWS Marketplace 中的 Claude Enterprise**：公司可以在单个席位中为员工提供 Chat、Claude Cowork 和 Claude Code，并配备企业管理控制功能。
* **Amazon Bedrock 上的 Claude 桌面版**：员工在 Claude 桌面应用中工作，包括 Chat、Claude Cowork 和 Claude Code，请求通过公司自己的 AWS 账户中的 Amazon Bedrock 运行。

如需开始使用，请联系您的 AWS 或 Anthropic 客户团队。
