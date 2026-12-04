# 通过 AWS AI 工厂在本地运行 Claude

**日期：** 2026-12-02 00:00 UTC
**链接：** https://claude.com/resources/articles/run-claude-on-premises-via-AWS-AI-factories

---

Claude 现已可通过 AWS AI 工厂使用，让企业能够在自己的数据中心运行 Claude，部署由 AWS 构建并运营。\* 使用 AWS AI 工厂时，客户提供数据中心空间、电力和制冷，AWS 则以与任何 AWS 区域相同的安全和运维标准来管理部署。Claude 通过 AWS AI 工厂内的 Amazon Bedrock 提供服务，推理完全在客户自己数据中心内的 AI 基础设施上运行，因此输入和输出都保留在本地。

## 专为受监管和主权工作负载打造

各行业客户都希望在自己的数据中心运行最强大的 AI 模型。有些客户需要专用计算资源，而另一些则在高度监管的行业或严格的数据主权法律下工作，需要保留数据在本地。保护敏感知识产权的芯片制造商、运行专有策略的交易公司，以及需要主权基础设施进行网络防御的国家机构，都可以从在关键工作负载上运行 Claude 中受益。但建立所需的 AI 基础设施需要专业知识、多年的努力，并增加持续的运维复杂性。

通过 AWS AI 工厂使用 Claude 消除了这些障碍，让你可以：

* **访问 Claude 的最新模型：** 使用 Claude Opus、Claude Sonnet 和 Claude Haiku 模型构建代理和应用程序。Claude Fable 模型的访问权限因地区而异。新模型将在 AWS 区域推出时在你的 AI 工厂中可用，具有相同的 Bedrock 功能和 API。
* **将敏感数据保留在本地：** 推理完全在你数据中心的基础设施上运行，提示和输出保留在你自己的环境中。Anthropic 的[企业前沿保障措施](https://claude.com/resources/articles/zero-data-retention-with-enterprise-frontier-safeguards)（公开测试版）将可用。
* **让 AWS 处理基础设施：** AWS 部署并运营你的数据中心，你和 AWS 共同商定操作员国籍和安全许可。上线后，你的 AI 工厂将连接到你已经使用的 AWS 服务、工具和数据管道。
