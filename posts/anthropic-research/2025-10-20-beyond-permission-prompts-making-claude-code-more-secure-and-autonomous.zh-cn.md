OpenAI Get "https://api.openai.com/v1/models": dial tcp 128.242.240.93:443: i/o timeout
# 超越权限提示：让 Claude Code 更加安全且自主

**日期：** 2025-10-20 00:00 UTC
**链接：** https://www.anthropic.com/research/claude-code-sandboxing

---

### 01 确保 Claude Code 用户的安全

在 [Claude Code](https://www.claude.com/product/claude-code) 中，Claude 与您协作编写、测试和调试代码，导航您的代码库，编辑多个文件，并运行命令以验证其工作成果。赋予 Claude 如此多的代码库和文件访问权限可能会引入风险，尤其是在面对提示注入攻击的情况下。

为了解决这一问题，我们在 Claude Code 中引入了两项基于沙箱技术的新功能。这两项功能旨在为开发者提供一个更安全的工作环境，同时允许 Claude 以更自主的方式运行，并减少权限提示。在我们的内部使用中发现，沙箱技术能安全地将权限提示减少 84%。通过定义 Claude 可以自由工作的特定边界，这些功能增强了安全性和自主性。

## 确保 Claude Code 用户的安全

Claude Code 基于权限模型运行：默认情况下，它是只读的，这意味着在进行任何修改或运行任何命令之前，它都会请求权限。存在一些例外情况：我们自动允许像 echo 或 cat 这样的安全命令，但大多数操作仍需明确批准。

不断点击“批准”会拖慢开发周期，并可能导致“批准疲劳”，即用户可能不会仔细关注他们正在批准的内容，从而反过来使开发过程变得不安全。

为了解决这个问题，我们为 Claude Code 推出了沙箱功能。

## 沙箱技术：一种更安全、更自主的方法

沙箱技术创建了预定义的边界，Claude 可以在其中更自由地工作，而无需为每个操作请求权限。启用沙箱后，您将大幅减少权限提示，并提高安全性。

我们的沙箱方法建立在操作系统级别的功能之上，以实现两个边界：

1. **文件系统隔离**，确保 Claude 只能访问或修改特定的目录。这对于防止被提示注入的 Claude 修改敏感的系统文件尤为重要。
2. **网络隔离**，确保 Claude 只能连接到经过批准的服务器。这可以防止被提示注入的 Claude 泄露敏感信息或下载恶意软件。

值得注意的是，有效的沙箱需要*同时*具备文件系统和网络隔离。如果没有网络隔离，受感染的代理可能会窃取 SSH 密钥等敏感文件；如果没有文件系统隔离，受感染的代理可以轻松逃逸沙箱并获得网络访问权限。正是通过结合使用这两种技术，我们才能为 Claude Code 用户提供更安全、更快速的代理体验。

### Claude Code 中的两项新沙箱功能

#### 沙箱化 Bash 工具：无需权限提示的安全 Bash 执行

我们引入了[一个新的沙箱运行时](https://docs.claude.com/en/docs/claude-code/sandboxing)，目前作为研究预览版以测试版形式提供，它允许您定义代理可以访问的确切目录和网络主机，而无需启动和管理容器的开销。这可用于对任意进程、代理和 MCP 服务器进行沙箱隔离。它也可以作为[开源研究预览版](https://github.com/anthropic-experimental/sandbox-runtime)使用。

在 Claude Code 中，我们使用此运行时对 Bash 工具进行沙箱隔离，允许 Claude 在您设定的定义限制内运行命令。在安全的沙箱内，Claude 可以更加自主地运行，并在没有权限提示的情况下安全执行命令。如果 Claude 试图访问沙箱*之外*的内容，您会立即收到通知，并可以选择是否允许。

我们在操作系统级别的原语（如 [Linux bubblewrap](https://github.com/containers/bubblewrap) 和 MacOS seatbelt）之上构建了这一功能，以在操作系统级别强制实施这些限制。它们不仅涵盖 Claude Code 的直接交互，还涵盖由命令生成的任何脚本、程序或子进程。如上所述，此沙箱强制实施以下两点：

1. **文件系统隔离**，允许对当前工作目录进行读写访问，但阻止修改该目录之外的任何文件。
2. **网络隔离**，仅允许通过连接到沙箱外运行的代理服务器的 Unix 域套接字进行互联网访问。该代理服务器强制执行对进程可连接域名的限制，并处理对新请求域名的用户确认。如果您希望进一步提高安全性，我们也支持自定义此代理，以强制实施对出站流量的任意规则。

这两个组件都是可配置的：您可以轻松选择允许或禁止特定的文件路径或域名。

Claude Code 的沙箱架构通过文件系统和网络控制来隔离代码执行，自动允许安全操作，阻止恶意操作，并仅在需要时请求权限。

沙箱技术确保即使成功的提示注入也被完全隔离，不会影响整体用户安全。这样，被攻陷的 Claude Code 就无法窃取您的 SSH 密钥，或向攻击者的服务器发送回传数据。

要开始使用此功能，请在 Claude Code 中运行 /sandbox，并查看有关我们安全模型的[更多技术细节](https://docs.claude.com/en/docs/claude-code/sandboxing)。

为了帮助其他团队构建更安全的代理，我们已[开源](https://github.com/anthropic-experimental/sandbox-runtime)了此功能。我们认为，其他团队应考虑将其代理采用此项技术，以增强其代理的安全态势。

#### 网页版 Claude Code：在云端安全运行 Claude Code

今天，我们还发布了[网页版 Claude Code](https://docs.claude.com/en/docs/claude-code/claude-code-on-the-web)，使用户能够在云端的隔离沙箱中运行 Claude Code。网页版 Claude Code 在隔离的沙箱中执行每个 Claude Code 会话，以安全且可靠的方式完全访问其服务器。我们设计此沙箱以确保敏感凭据（如 git 凭据或签名密钥）永远不会存在于沙箱内的 Claude Code 中。这样，即使沙箱中运行的代码被攻陷，用户也能免受进一步危害。

网页版 Claude Code 使用自定义代理服务，透明地处理所有 git 交互。在沙箱内部，git 客户端使用自定义构建的作用域凭据向此服务进行身份验证。代理验证此凭据和 git 交互的内容（例如，确保仅推送到配置的分支），然后在将请求发送到 GitHub 之前附加正确的身份验证令牌。

Claude Code 的 Git 集成通过安全代理路由命令，该代理验证身份验证令牌、分支名称和仓库目标——允许安全的版本控制工作流，同时防止未经授权的推送。

## 开始使用

我们新的沙箱化 Bash 工具和网页版 Claude Code 为使用 Claude 进行工程工作的开发者在安全性和生产力方面提供了实质性改进。

要开始使用这些工具：

1. 在 Claude 中运行 `/sandbox`，并查看我们关于如何配置此沙箱的[文档](https://docs.claude.com/en/docs/claude-code/sandboxing)。
2. 前往 [claude.com/code](http://claude.ai/code) 试用网页版 Claude Code。

或者，如果您正在构建自己的代理，请查看我们的[开源沙箱代码](https://github.com/anthropic-experimental/sandbox-runtime)，并考虑将其集成到您的工作中。我们期待看到您构建的内容。

要了解有关网页版 Claude Code 的更多信息，请查看我们的[发布博客文章](https://www.anthropic.com/news/claude-code-on-the-web)。

## 致谢

### 贡献者

本文由 David Dworken 和 Oliver Weller-Davies 撰写，Meaghan Choi、Catherine Wu、Molly Vorwerck、Alex Isken、Kier Bradwell 和 Kevin Garcia 参与贡献。

### 致谢

本文由 David Dworken 和 Oliver Weller-Davies 撰写，Meaghan Choi、Catherine Wu、Molly Vorwerck、Alex Isken、Kier Bradwell 和 Kevin Garcia 参与贡献。
