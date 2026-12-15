# Workload Authorization Grant：面向安全智能体访问的开放标准

**日期：** 2026-12-08 00:00 UTC
**链接：** https://claude.com/resources/articles/workload-authorization-grant

---

今天我们推出对 Workload Authorization Grant（WAG）的支持。这是一项基于 OAuth 构建的开放标准，可让智能体以可追溯的身份和限定范围的访问权限来访问工具与系统。这让企业能够对自己的智能体拥有更强的控制力和可见性，从而更轻松、更安全地实现规模化部署。

WAG 由 Anthropic 参与共同起草，并已在 Claude Tag 和 Claude Managed Agents 中以测试版形式获得支持。

## **智能体需要各自的凭据，才能安全、可扩展地访问系统**

如今的授权模式通常假定每个请求背后都有一个人。当智能体代表某一个人行事、可以使用其登录凭据时，这种方式是可行的；但当智能体代表团队和组织工作时，这种方式就行不通了——此时它们往往依赖共享的 API 密钥或服务账号。当凭据没有绑定到单个智能体时：

* 系统无法分辨是哪个智能体在调用
* 智能体往往会获得超出其需要的访问权限
* 要停用某一个智能体，就意味着要为所有智能体更换密钥

有了 WAG，每个智能体都会从其所在平台（例如 Claude Tag 或 Claude Managed Agents）获得自己的短期凭据。智能体将该凭据出示给系统的授权服务器，服务器会验证它是否来自受信任的平台，然后返回一个访问令牌。这里没有共享密钥，访问权限也被限定在该智能体的权限范围内。

这种方式让企业拥有更强的可见性和控制力。每个智能体都可以跨系统进行追溯，并且只被赋予所需的访问权限。由于不存在共享密钥，可以轻松撤销访问权限，而不会影响其他部署。

## **智能体平台、MCP 服务器和身份提供商正在加入支持**

WAG 是一项开放标准，因此任何智能体平台、MCP 服务器或身份提供商都可以采用它：

* **智能体平台**签发 WAG，让智能体能够在整个组织内运作，同时其访问权限可被安全团队看到并加以控制。Claude Managed Agents 从凭据保管库中签发 WAG，因此长期运行的智能体无需存储 API 密钥即可访问 MCP 服务器。在 Claude Tag 中，管理员可以使用[联合智能体访问](https://claude.com/docs/claude-tag/admins/federated-access/overview)来选择哪些 Slack 频道可以访问某个系统。
* **MCP 服务器**接受 WAG，让智能体能够在其中执行操作，并且每个请求都绑定到特定的智能体。Datadog 和 PostHog 已在其 MCP 服务器中支持 WAG。Datadog 基于 Claude Managed Agents 构建的智能体使用 WAG 登录其 MCP 服务器并为用户完成任务。
* **身份提供商**位于智能体与 MCP 服务器之间，因此服务器只需信任公司的身份提供商，而不必分别信任每一个智能体平台。智能身份提供商 Defakto 现已支持 WAG，Okta 正在构建相关支持。

CVS Health 使用 WAG 将基于 Claude Managed Agents 构建的智能体连接到其内部 MCP 服务器。通过将这一配置纳入其受支持的参考架构，组织内各团队都能构建智能体，而无需管理员逐一手动配置。

## **作为一项开放标准构建**

WAG 已作为一份 [IETF 草案](https://datatracker.ietf.org/doc/html/draft-carleton-workload-authz-grant)提出，由来自 Anthropic、Defakto、Okta、OpenAI 和 Ping Identity 的工程师共同起草。它构建于 OAuth 之上——这是大多数应用已用于授予访问权限的标准。我们鼓励智能体平台和 MCP 服务器的开发者进一步了解如何支持 WAG。

## **开始使用**

WAG 现已在 Claude Tag 中作为公开测试版推出，并在 Claude Managed Agents 中面向[托管](https://platform.claude.com/docs/en/managed-agents/overview)和[自托管](https://platform.claude.com/docs/en/managed-agents/self-hosted)部署提供私有测试版。要开始使用，请[查阅文档](https://claude.com/docs/claude-tag/admins/federated-access/authorization-server)了解 Claude Tag，或[申请访问权限](https://claude.com/form/workload-authorization-grants)以使用 Claude Managed Agents。

如果你正在构建 MCP 服务器，可以了解如何[接受来自 Claude Managed Agents 的 WAG](https://platform.claude.com/docs/en/managed-agents/accept-workload-authorization-grants)，或使用[协议扩展](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/experimental/workload-identity-federation.mdx)添加对任意智能体平台的支持。

要在智能体平台或其他工具中采用 WAG，请阅读[规范](https://datatracker.ietf.org/doc/draft-carleton-workload-authz-grant/)，并在 [GitHub](https://github.com/pcarleton/draft-carleton-workload-authz-grant) 上关注其开发进展。
