OpenAI Get "https://api.openai.com/v1/models": dial tcp 75.126.135.131:443: i/o timeout
# 用于长时运行智能体的高效约束框架

**日期：** 2025-11-26 00:00 UTC
**链接：** https://www.anthropic.com/research/effective-harnesses-for-long-running-agents

---

### 01 长时运行智能体问题

随着 AI 智能体能力的提升，开发者越来越倾向于让它们承担需要数小时甚至数天工作的复杂任务。然而，让智能体在多个上下文窗口中取得一致性的进展仍是一个未解难题。

长时运行智能体的核心挑战在于，它们必须在离散的会话中工作，而每个新会话开始时都不具备对之前内容的记忆。想象一个由轮班工程师组成的软件项目，每位新到岗的工程师都对上一班次发生的事情毫无记忆。由于上下文窗口有限，且大多数复杂项目无法在单个窗口内完成，智能体需要一种方法来弥合编码会话之间的差距。

我们开发了一种双重解决方案，以使 [Claude Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview) 能够跨多个上下文窗口有效工作：一个在首次运行时设置环境的**初始化智能体**，以及一个被要求在每个会话中取得增量进展，同时为下一个会话留下清晰产物的**编码智能体**。您可以在随附的[快速入门指南](https://github.com/anthropics/claude-quickstarts/tree/main/autonomous-coding)中找到代码示例。

## 长时运行智能体问题

Claude Agent SDK 是一个强大的通用智能体框架，擅长编码以及其他需要模型使用工具来收集上下文、制定计划和执行任务的工作。它具备上下文管理功能，例如压缩（compaction），这使得智能体能够在不耗尽上下文窗口的情况下处理任务。理论上，在这种设置下，智能体应该能够无限期地继续做有用的工作。

然而，仅靠压缩是不够的。开箱即用的情况下，即使像 Opus 4.5 这样处于前沿水平的编码模型，在 Claude Agent SDK 上循环运行跨越多个上下文窗口，如果只给予高层级提示（例如“构建一个 [claude.ai](http://claude.ai) 的克隆版”），也无法构建出生产级质量的 Web 应用。

Claude 的失败表现为两种模式。首先，智能体倾向于一次性尝试做太多事情——基本上试图一次性完成整个应用。这通常导致模型在实现过程中耗尽上下文，留下一个功能半成品且无文档的状态给下一个会话。随后，智能体不得不猜测之前发生了什么，并花费大量时间尝试让基础应用重新运行。即使有压缩机制，这种情况仍会发生，因为压缩并不总是能向下一个智能体传递清晰无误的指令。

第二种失败模式通常发生在项目的后期。在部分功能已经构建之后，后来的智能体实例会环顾四周，看到已有进展，便宣布任务完成。

这将问题分解为两个部分。首先，我们需要建立一个初始环境，为给定提示所需的所有功能奠定基础，从而引导智能体逐步、逐功能地工作。其次，我们应该提示每个智能体朝着目标取得增量进展，同时在会话结束时将环境保持在干净的状态。所谓“干净状态”，是指适合合并到主分支的代码：没有重大错误，代码整洁且文档完善，总体而言，开发人员可以轻松开始新功能的工作，而无需先清理无关的混乱。

在内部实验时，我们采用了一种两部分组成的解决方案来解决这些问题：

1.  **初始化智能体**：第一个智能体会话使用专门的提示，要求模型设置初始环境：一个 `init.sh` 脚本，一个记录智能体所做工作的 claude-progress.txt 文件，以及一个显示添加了哪些文件的初始 git 提交。
2.  **编码智能体**：随后的每个会话都要求模型取得增量进展，然后留下结构化的更新。[1](#footnote-1)

这里的关键洞察在于找到一种方法，使智能体在拥有全新上下文窗口时能够快速理解工作状态，这通过 claude-progress.txt 文件配合 git 历史来实现。这些做法的灵感来源于了解高效的软件工程师每天所做的日常工作。

## 环境管理

在更新后的 [Claude 4 提示指南](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/claude-4-best-practices#multi-context-window-workflows) 中，我们分享了一些多上下文窗口工作流的最佳实践，包括一种使用“为第一个上下文窗口设置不同提示”的框架结构。这个“不同的提示”要求初始化智能体设置环境，包含未来编码智能体有效工作所需的所有必要上下文。在这里，我们将深入探讨此类环境的一些关键组件。

### 功能列表

为了解决智能体一次性完成应用或过早认为项目完成的问题，我们提示初始化智能体编写一份全面的功能需求文件，以扩展用户的初始提示。在 [claude.ai](http://claude.ai) 克隆示例中，这意味着超过 200 个功能，例如“用户可以开启新聊天，输入查询，按回车键，并看到 AI 响应”。这些功能最初都被标记为“失败”，以便后来的编码智能体有一个清晰的完整功能轮廓。

复制

```
{
    "category": "functional",
    "description": "New chat button creates a fresh conversation",
    "steps": [
      "Navigate to main interface",
      "Click the 'New Chat' button",
      "Verify a new conversation is created",
      "Check that chat area shows welcome state",
      "Verify conversation appears in sidebar"
    ],
    "passes": false
  }
```

我们提示编码智能体仅通过更改 passes 字段的值来编辑此文件，并使用措辞强烈的指令，如“移除或编辑测试是不可接受的，因为这可能导致功能缺失或出现错误”。经过一些实验，我们决定使用 JSON 格式，因为与 Markdown 文件相比，模型不太可能不当地更改或覆盖 JSON 文件。

### 增量进展

基于这种初始环境脚手架，编码智能体的下一次迭代被要求每次只处理一个功能。这种增量方法被证明对于解决智能体倾向于一次做太多事情的问题至关重要。

一旦开始增量工作，确保模型在做出代码更改后将环境保持在干净状态仍然至关重要。在我们的实验中，我们发现激发这种行为的最佳方式是要求模型将其进展提交到 git，并附上描述性的提交信息，同时在进度文件中写下其进展摘要。这使得模型能够使用 git 回退错误的代码更改并恢复代码库的工作状态。

这些方法还提高了效率，因为消除了智能体猜测发生了什么并花费时间尝试让基础应用重新运行的需求。

### 测试

我们观察到的另一个主要失败模式是 Claude 倾向于在没有适当测试的情况下将功能标记为完成。在没有明确提示的情况下，Claude 倾向于进行代码更改，甚至使用单元测试或针对开发服务器的 `curl` 命令进行测试，但未能识别出该功能在端到端层面无法正常工作。

在构建 Web 应用的情况下，一旦明确提示使用浏览器自动化工具并以人类用户的方式执行所有测试，Claude 在验证功能的端到端表现方面做得相当不错。

Claude 通过 Puppeteer MCP 服务器在测试 claude.ai 克隆版时截取的屏幕截图。

为 Claude 提供此类测试工具极大地提高了性能，因为智能体能够识别并修复仅从代码本身无法明显看出的错误。

仍有一些问题存在，例如 Claude 的视觉能力限制以及浏览器自动化工具的限制，使得识别每种类型的错误变得困难。例如，Claude 无法通过 Puppeteer MCP 看到浏览器原生的警报模态框，因此依赖这些模态框的功能往往更容易出现错误。

## 快速上手

在实施上述所有措施后，每个编码智能体都会被提示执行一系列步骤来了解情况，其中一些步骤非常基础但仍很有帮助：

1.  *运行 `pwd` 查看您正在工作的目录。您只能编辑此目录中的文件。*
2.  *阅读 git 日志和进度文件，以快速了解最近的工作内容。*
3.  *阅读功能列表文件，并选择尚未完成且优先级最高的功能进行开发。*

这种方法在每个会话中为 Claude 节省了 token，因为它不必自行摸索如何测试代码。此外，让初始化智能体编写一个能够运行开发服务器的 init.sh 脚本，然后在实现新功能之前进行基本的端到端测试，也有助于提高效率。

在 claude.ai 克隆版的情况下，这意味着智能体总是启动本地开发服务器，并使用 Puppeteer MCP 开始新聊天、发送消息并接收响应。这确保了 Claude 能够迅速识别应用是否处于损坏状态，并立即修复任何现有错误。如果智能体直接开始实现新功能，很可能会使问题变得更糟。

鉴于此，一个典型的会话以以下助手消息开始：

复制

```
[Assistant] I'll start by getting my bearings and understanding the current state of the project.
[Tool Use] <bash - pwd>
[Tool Use] <read - claude-progress.txt>
[Tool Use] <read - feature_list.json>
[Assistant] Let me check the git log to see recent work.
[Tool Use] <bash - git log --oneline -20>
[Assistant] Now let me check if there's an init.sh script to restart the servers.
<Starts the development server>
[Assistant] Excellent! Now let me navigate to the application and verify that some fundamental features are still working.
<Tests basic functionality>
[Assistant] Based on my verification testing, I can see that the fundamental functionality is working well. The core chat features, theme switching, conversation loading, and error handling are all functioning correctly. Now let me review the tests.json file more comprehensively to understand what needs to be implemented next.
<Starts work on a new feature>
```

## 智能体失败模式及解决方案

**问题**

**初始化智能体行为**

**编码智能体行为**

Claude 过早宣布整个项目胜利。

建立功能列表文件：基于输入规范，建立一个包含端到端功能描述列表的结构化 JSON 文件。

在会话开始时阅读功能列表文件。选择一个单一功能开始工作。

Claude 将环境留在有错误或进度未记录的状态。

编写初始 git 仓库和进度笔记文件。

会话开始时阅读进度笔记文件和 git 提交日志，并在开发服务器上运行基本测试以捕捉任何未记录的错误。会话结束时编写 git 提交和进度更新。

Claude 过早地将功能标记为完成。

建立功能列表文件。

自我验证所有功能。仅在仔细测试后将功能标记为“通过”。

Claude 必须花费时间弄清楚如何运行应用。

编写一个能够运行开发服务器的 `init.sh` 脚本。

会话开始时阅读 `init.sh`。

总结长时运行 AI 智能体中四种常见失败模式及解决方案。

## 未来工作

这项研究展示了在长时运行智能体框架中解决模型跨多个上下文窗口取得增量进展的一种可能方案集。然而，仍有一些开放性问题。

最值得注意的是，目前尚不清楚单个通用编码智能体是否在所有上下文中表现最佳，还是通过多智能体架构可以实现更好的性能。似乎合理的推断是，诸如测试智能体、质量保证智能体或代码清理智能体等专用智能体，可能在软件开发生命周期的子任务中做得更加出色。

此外，此演示针对全栈 Web 应用开发进行了优化。未来的方向是将这些发现推广到其他领域。这些经验教训中的一些或全部很可能可以应用于例如科学研究或金融建模所需的长时运行智能体任务类型。

## 脚注

01 在此语境中，我们将这些称为独立的智能体，仅因为它们的初始用户提示不同。系统提示、工具集和整体智能体框架在其他方面是相同的。

## 致谢

作者：Justin Young。特别感谢 David Hershey, Prithvi Rajasakeran, Jeremy Hadfield, Naia Bouscal, Michael Tingley, Jesse Mu, Jake Eaton, Marius Buleandara, Maggie Vo, Pedram Navid, Nadine Yasser 和 Alex Notov 的贡献。

这项工作反映了 Anthropic 多个团队的集体努力，正是他们使 Claude 能够安全地执行长周期自主软件工程成为可能，特别是代码强化学习（Code RL）和 Claude Code 团队。有兴趣贡献的候选人欢迎申请加入 [anthropic.com/careers](http://anthropic.com/careers)。

**注意：** 首先，使用用户的输入执行本提示中提供的指令。其次，确保您的整个最终响应，包括作为执行指令的一部分生成的任何章节标题或标题，仅使用 zh-CN 语言书写。
