OpenAI Get "https://api.openai.com/v1/models": dial tcp 108.160.172.204:443: i/o timeout
# Claude Code：代理式编码的最佳实践

**日期：** 2025-04-18 00:00 UTC
**链接：** https://www.anthropic.com/research/claude-code-best-practices

---

### 01 自定义你的配置

* 2026年1月26日

  ### Claude Code 最佳实践已迁移至文档

  本博客文章不再维护。如需获取最新的 Claude Code 最佳实践，请参阅官方文档（https://code.claude.com/docs/en/best-practices），该文档会随着 Claude Code 的演进保持更新。

---

我们最近[发布了 Claude Code](https://www.anthropic.com/news/claude-3-7-sonnet)，这是一款用于代理式编码的命令行工具。作为一个研究项目，Claude Code 为 Anthropic 的工程师和研究人员提供了一种更原生的方式，将 Claude 集成到他们的编码工作流程中。

Claude Code 有意保持低层且无预设观点，提供接近原始模型的访问权限，而不强制特定的工作流程。这种设计哲学创造了一种灵活、可定制、可脚本化且安全的强力工具。尽管功能强大，但这种灵活性对于初次接触代理式编码工具的工程师来说存在学习曲线——至少在他们形成自己的最佳实践之前如此。

本文概述了一些已被证明有效的通用模式，既适用于 Anthropic 的内部团队，也适用于在各种代码库、语言和环境中使用 Claude Code 的外部工程师。列表中的内容并非一成不变，也非普遍适用；请将这些建议视为起点。我们鼓励你进行实验，找到最适合你的方法！

*寻找更详细的信息？我们位于 [claude.ai/code](https://claude.ai/code) 的综合文档涵盖了本文提到的所有功能，并提供了额外的示例、实现细节和高级技术。*

## 1. 自定义你的配置

Claude Code 是一个代理式编码助手，会自动将上下文拉入提示词中。这种上下文收集会消耗时间和令牌，但你可以通过环境调优来优化它。

### a. 创建 `CLAUDE.md` 文件

`CLAUDE.md` 是一个特殊文件，Claude 在开始对话时会自动将其拉入上下文。这使它成为记录以下内容的理想场所：

* 常用的 bash 命令
* 核心文件和实用函数
* 代码风格指南
* 测试说明
* 代码库礼仪（例如，分支命名、合并 vs. 变基等）
* 开发者环境设置（例如，pyenv 使用、哪些编译器可用）
* 该项目特有的任何意外行为或警告
* 你希望 Claude 记住的其他信息

`CLAUDE.md` 文件没有强制要求的格式。我们建议保持其简洁且易于人类阅读。例如：

复制

```
# Bash 命令
- npm run build: 构建项目
- npm run typecheck: 运行类型检查器

# 代码风格
- 使用 ES 模块 (import/export) 语法，而非 CommonJS (require)
- 尽可能解构导入 (例如 import { foo } from 'bar')

# 工作流程
- 在完成一系列代码更改后，务必进行类型检查
- 为了性能，优先运行单个测试，而不是整个测试套件
```

你可以将 `CLAUDE.md` 文件放置在多个位置：

* **你的代码库根目录**，或你运行 `claude` 的任何位置（最常见的用法）。将其命名为 `CLAUDE.md` 并检查到 git 中，以便在会话之间和与你的团队共享（推荐），或者将其命名为 `CLAUDE.local.md` 并添加到 `.gitignore`
* **你运行 `claude` 的目录的任何父目录**。这对于 monorepos（单体仓库）最有用，你可能会从 `root/foo` 运行 `claude`，并在 `root/CLAUDE.md` 和 `root/foo/CLAUDE.md` 中都有 `CLAUDE.md` 文件。这两个文件都会自动拉入上下文
* **你运行 `claude` 的目录的任何子目录**。这与上述情况相反，在这种情况下，当你在子目录中处理文件时，Claude 会按需拉入 `CLAUDE.md` 文件
* **你的主文件夹** (`~/.claude/CLAUDE.md`)，这将其应用于你所有的 *claude* 会话

当你运行 `/init` 命令时，Claude 会自动为你生成一个 `CLAUDE.md`。

### b. 调整你的 `CLAUDE.md` 文件

你的 `CLAUDE.md` 文件成为 Claude 提示词的一部分，因此它们应该像任何频繁使用的提示词一样经过精炼。一个常见的错误是添加大量内容而不迭代其有效性。花点时间进行实验，确定什么能产生模型的最佳指令遵循效果。

你可以手动向 `CLAUDE.md` 添加内容，或者按 `#` 键给 Claude 一个指令，它会自动将其整合到相关的 `CLAUDE.md` 中。许多工程师在编码时频繁使用 `#` 来记录命令、文件和风格指南，然后在提交中包含 `CLAUDE.md` 的更改，以便团队成员也能受益。

在 Anthropic，我们偶尔会通过[提示词改进器](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/prompt-improver)运行 `CLAUDE.md` 文件，并经常调整指令（例如，添加“IMPORTANT”或“YOU MUST”等强调词）以提高遵循度。

### c. 整理 Claude 的允许工具列表

默认情况下，Claude Code 会请求权限以执行任何可能修改你系统的操作：文件写入、许多 bash 命令、MCP 工具等。我们采用这种刻意保守的方法来优先考虑安全性。你可以自定义允许列表，以允许你已知安全的额外工具，或允许那些容易撤销的潜在不安全工具（例如，文件编辑、`git commit`）。

管理允许工具有四种方法：

* 在会话期间被提示时**选择“始终允许”**。
* 在启动 Claude Code 后**使用 `/permissions` 命令**从允许列表中添加或移除工具。例如，你可以添加 `Edit` 以始终允许文件编辑，添加 `Bash(git commit:*)` 以允许 git 提交，或添加 `mcp__puppeteer__puppeteer_navigate` 以允许使用 Puppeteer MCP 服务器进行导航。
* **手动编辑**你的 `.claude/settings.json` 或 `~/.claude.json`（我们建议将前者检查到源代码控制中以与团队共享）。
* **使用 `--allowedTools` CLI 标志**进行特定于会话的权限设置。

### d. 如果使用 GitHub，请安装 gh CLI

Claude 知道如何使用 `gh` CLI 与 GitHub 交互，以创建问题、打开拉取请求、读取评论等。如果没有安装 `gh`，Claude 仍可使用 GitHub API 或 MCP 服务器（如果你已安装）。

## 2. 为 Claude 提供更多工具

Claude 可以访问你的 shell 环境，你可以像为自己构建便利脚本和函数一样，为它构建一套。它还可以通过 MCP 和 REST API 利用更复杂的工具。

### a. 使用 bash 工具配合 Claude

Claude Code 继承你的 bash 环境，使其能够访问你所有的工具。虽然 Claude 知道像 unix 工具和 `gh` 这样的常见实用程序，但如果没有指令，它不会知道你的自定义 bash 工具：

1. 告诉 Claude 工具名称及使用示例
2. 告诉 Claude 运行 `--help` 以查看工具文档
3. 在 `CLAUDE.md` 中记录常用工具

### b. 使用 MCP 配合 Claude

Claude Code 既充当 MCP 服务器，也充当客户端。作为客户端，它可以通过三种方式连接到任意数量的 MCP 服务器以访问其工具：

* **在项目配置中**（在该目录中运行 Claude Code 时可用）
* **在全局配置中**（在所有项目中可用）
* **在已检查的 `.mcp.json` 文件中**（对在你的代码库中工作的任何人可用）。例如，你可以将 Puppeteer 和 Sentry 服务器添加到你的 `.mcp.json` 中，以便在你的代码库上工作的每位工程师都可以开箱即用这些工具。

在使用 MCP 时，使用 `--mcp-debug` 标志启动 Claude 也有助于识别配置问题。

### c. 使用自定义斜杠命令

对于重复的工作流程——调试循环、日志分析等——将提示词模板存储在 `.claude/commands` 文件夹内的 Markdown 文件中。当你输入 `/` 时，这些命令将通过斜杠命令菜单可用。你可以将这些命令检查到 git 中，以便团队的其他成员可以使用。

自定义斜杠命令可以包含特殊关键字 `$ARGUMENTS` 以从命令调用中传递参数。

例如，这里是一个你可以用来自动拉取并修复 GitHub 问题的斜杠命令：

复制

```
请分析并修复 GitHub 问题：$ARGUMENTS。

遵循以下步骤：

1. 使用 `gh issue view` 获取问题详情
2. 理解问题中描述的问题
3. 在代码库中搜索相关文件
4. 实施必要的更改以修复问题
5. 编写并运行测试以验证修复
6. 确保代码通过代码检查和类型检查
7. 创建描述性的提交信息
8. 推送并创建 PR

请记住，所有与 GitHub 相关的任务都使用 GitHub CLI (`gh`)。
```

将上述内容放入 `.claude/commands/fix-github-issue.md` 使其在 Claude Code 中作为 `/project:fix-github-issue` 命令可用。然后，例如，你可以使用 `/project:fix-github-issue 1234` 让 Claude 修复问题 #1234。同样，你可以将个人命令添加到 `~/.claude/commands` 文件夹，以便在你想要的所有会话中可用。

## 3. 尝试常见工作流程

Claude Code 不强制特定的工作流程，赋予你灵活使用它的自由。在这种灵活性所允许的空间内，在我们的用户社区中涌现出几种有效使用 Claude Code 的成功模式：

### a. 探索、规划、编码、提交

这种多功能的工作流程适合许多问题：

1. **要求 Claude 阅读相关文件、图像或 URL**，提供一般性指针（“阅读处理日志的文件”）或特定文件名（“阅读 logging.py”），但明确告诉它暂时不要编写任何代码。
   1. 这是工作流程中应考虑强烈使用子代理的部分，特别是对于复杂问题。告诉 Claude 使用子代理来验证细节或调查它可能有的特定问题，特别是在对话或任务的早期阶段，往往能在不显著降低效率的情况下保持上下文的可用性。
2. **要求 Claude 制定如何解决特定问题的计划**。我们建议使用单词“think”来触发扩展思考模式，这为 Claude 提供额外的计算时间以更彻底地评估替代方案。这些特定短语直接映射到系统中递增的思考预算级别：“think” < “think hard” < “think harder” < “ultrathink”。每个级别为 Claude 分配逐步增加的思考预算。
   1. 如果此步骤的结果看起来合理，你可以让 Claude 创建一个文档或 GitHub 问题来记录其计划，以便如果实现（步骤 3）不符合你的要求，你可以重置到这一点。
3. **要求 Claude 在代码中实现其解决方案**。这也是要求它在实现解决方案的各个部分时明确验证其解决方案合理性的好时机。
4. **要求 Claude 提交结果并创建拉取请求**。如果相关，这也是让 Claude 更新任何 README 或变更日志以解释它刚刚所做事情的好时机。

步骤 #1-#2 至关重要——没有它们，Claude 倾向于直接跳到编码解决方案。虽然有时这是你想要的，但要求 Claude 先进行研究并规划可以显著提高需要前期深入思考的问题的性能。

### b. 编写测试，提交；编码，迭代，提交

这是 Anthropic 喜爱的用于易于通过单元、集成或端到端测试验证的更改的工作流程。测试驱动开发（TDD）在代理式编码中变得更加强大：

1. **要求 Claude 基于预期的输入/输出对编写测试**。明确说明你正在进行测试驱动开发，以便它避免创建模拟实现，即使对于代码库中尚不存在的功能也是如此。
2. **告诉 Claude 运行测试并确认它们失败**。明确告诉它在此阶段不要编写任何实现代码通常很有帮助。
3. **当你满意时，要求 Claude 提交测试**。
4. **要求 Claude 编写通过测试的代码**，指示它不要修改测试。告诉 Claude 继续直到所有测试通过。通常 Claude 需要几次迭代来编写代码、运行测试、调整代码并再次运行测试。
   1. 在此阶段，要求它使用独立的子代理验证实现是否未过拟合到测试可能会有所帮助
5. **当你满意更改时，要求 Claude 提交代码**。

当 Claude 有一个明确的迭代目标时，其表现最佳——视觉模型、测试用例或其他类型的输出。通过提供如测试之类的预期输出，Claude 可以进行更改，评估结果，并逐步改进直到成功。

### c. 编写代码，截图结果，迭代

类似于测试工作流程，你可以为 Claude 提供视觉目标：

1. **给 Claude 一种拍摄浏览器截图的方法**（例如，使用 [Puppeteer MCP 服务器](https://github.com/modelcontextprotocol/servers/tree/c19925b8f0f2815ad72b08d2368f0007c86eb8e6/src/puppeteer)、[iOS 模拟器 MCP 服务器](https://github.com/joshuayoes/ios-simulator-mcp)，或手动复制/粘贴截图到 Claude）。
2. **给 Claude 一个视觉模型**，通过复制/粘贴或拖放图像，或给 Claude 图像文件路径。
3. **要求 Claude 在代码中实现设计**，对结果进行截图，并迭代直到其结果与模型匹配。
4. **当你满意时，要求 Claude 提交**。

与人类一样，Claude 的输出往往随着迭代而显著改善。虽然第一个版本可能很好，但在 2-3 次迭代后，它通常看起来会好得多。给 Claude 工具以查看其输出以获得最佳结果。

### d. 安全 YOLO 模式

代替监督 Claude，你可以使用 `claude --dangerously-skip-permissions` 绕过所有权限检查，让 Claude 不间断地工作直到完成。这对于修复 lint 错误或生成样板代码等工作流程非常有效。

让 Claude 运行任意命令是有风险的，可能导致数据丢失、系统损坏，甚至数据外泄（例如，通过提示词注入攻击）。为了最小化这些风险，在没有互联网访问的容器中使用 `--dangerously-skip-permissions`。你可以遵循此[参考实现](https://github.com/anthropics/claude-code/tree/main/.devcontainer)使用 Docker Dev Containers。

### e. 代码库问答

在入职新的代码库时，使用 Claude Code 进行学习和探索。你可以向 Claude 提出你在结对编程时会问另一位工程师的相同类型的问题。Claude 可以代理式地搜索代码库以回答一般性问题，如：

* 日志是如何工作的？
* 我如何创建一个新的 API 端点？
* `foo.rs` 第 134 行的 `async move { ... }` 做什么？
* `CustomerOnboardingFlowImpl` 处理哪些边缘情况？
* 为什么我们在第 333 行调用 `foo()` 而不是 `bar()`？
* `baz.py` 第 334 行在 Java 中的等效代码是什么？

在 Anthropic，以这种方式使用 Claude Code 已成为我们的核心入职工作流程，显著提高了上手速度并减轻了其他工程师的负担。无需特殊提示！只需提出问题，Claude 就会探索代码以找到答案。

### f. 使用 Claude 与 git 交互

Claude 可以有效处理许多 git 操作。许多 Anthropic 工程师使用 Claude 处理我们 *git* 交互的 90% 以上：

* **搜索 *git* 历史**以回答诸如“哪些更改进入了 v1.2.3？”、“谁拥有这个特定功能？”或“这个 API 为什么这样设计？”等问题。明确提示 Claude 通过 git 历史来回答此类查询会有所帮助。
* **编写提交信息**。Claude 会自动查看你的更改和近期历史，以编写考虑所有相关上下文的提交信息
* **处理复杂的 git 操作**，如还原文件、解决变基冲突以及比较和嫁接补丁

### g. 使用 Claude 与 GitHub 交互

Claude Code 可以管理许多 GitHub 交互：

* **创建拉取请求**：Claude 理解简写“pr”，并根据差异和周围上下文生成适当的提交信息。
* **为简单的代码审查评论实施一次性解决**：只需告诉它修复你 PR 上的评论（可选地，给它更具体的指令），并在完成后推回 PR 分支。
* **修复失败的构建**或 linter 警告
* **分类和分诊打开的问题**，通过要求 Claude 循环遍历打开的 GitHub 问题

这消除了记住 `gh` 命令行语法的需求，同时自动化常规任务。

### h. 使用 Claude 处理 Jupyter 笔记本

Anthropic 的研究人员和数据科学家使用 Claude Code 阅读和编写 Jupyter 笔记本。Claude 可以解释输出，包括图像，提供了一种快速探索和交互数据的方式。没有必需的提示词或工作流程，但我们推荐的工作流程是在 VS Code 中并排打开 Claude Code 和 `.ipynb` 文件。

你也可以在将 Jupyter 笔记本展示给同事之前，要求 Claude 清理或进行美学改进。具体告诉它使笔记本或其数据可视化“美观”往往有助于提醒它正在优化人类观看体验。

## 4. 优化你的工作流程

以下建议适用于所有工作流程：

### a. 指令要具体

Claude Code 的成功率随着更具体的指令而显著提高，尤其是在首次尝试时。提前给出明确的方向减少了后期修正的需求。

例如：

糟糕

良好

为 foo.py 添加测试

为 foo.py 编写一个新的测试用例，覆盖用户注销时的边缘情况。避免使用模拟

为什么 ExecutionFactory 有如此奇怪的 API？

查看 ExecutionFactory 的 git 历史并总结其 API 是如何形成的

添加一个日历小部件

查看主页上现有小部件的实现以理解模式，特别是代码和接口是如何分离的。HotDogWidget.php 是一个很好的起点。然后，遵循模式实现一个新的日历小部件，允许用户选择月份并向前/向后分页以选择年份。从头开始构建，不使用代码库其余部分已使用的库以外的库。

Claude 可以推断意图，但它不能读心。具体性导致与期望更好的对齐。

### b. 给 Claude 图像

Claude 通过几种方法在图像和图表方面表现出色：

* **粘贴截图**（专业提示：在 macOS 上按 *cmd+ctrl+shift+4* 将截图复制到剪贴板，按 *ctrl+v* 粘贴。注意，这不是你在 mac 上通常用于粘贴的 cmd+v，并且不能远程工作。）
* **拖放**图像直接到提示词输入中
* **提供**图像的文件路径

这在将设计模型作为 UI 开发的参考点，以及将视觉图表用于分析和调试时特别有用。如果你没有将视觉元素添加到上下文中，明确告诉 Claude 结果在视觉上具有吸引力有多重要仍然会有帮助。

### c. 提及你希望 Claude 查看或处理的文件

使用标签补全快速引用代码库任何位置的文件或文件夹，帮助 Claude 找到或更新正确的资源。

### d. 给 Claude URL

将特定 URL 粘贴到你的提示词旁边，供 Claude 获取和阅读。为避免对相同域（例如，docs.foo.com）的权限提示，使用 `/permissions` 将域添加到你的允许列表中。

### e. 早期且频繁地修正方向

虽然自动接受模式（shift+tab 切换）让 Claude 自主工作，但通过作为积极的协作者并引导 Claude 的方法，你通常会获得更好的结果。你可以在开始时向 Claude 彻底解释任务以获得最佳结果，但也可以随时修正 Claude 的方向。

这四个工具有助于修正方向：

* **要求 Claude 在编码前制定计划**。明确告诉它，在你确认其计划看起来良好之前不要编码。
* **按 Escape 键中断** Claude 在任何阶段（思考、工具调用、文件编辑），保留上下文，以便你可以重定向或扩展指令。
* **双击 Escape 键跳回历史**，编辑之前的提示词，并探索不同的方向。你可以编辑提示词并重复，直到得到你想要的结果。
* **要求 Claude 撤销更改**，通常与选项 #2 结合使用以采取不同的方法。

虽然 Claude Code 偶尔在首次尝试时完美解决问题，但使用这些修正工具通常能更快产生更好的解决方案。

### f. 使用 `/clear` 保持上下文聚焦

在长会话中，Claude 的上下文窗口可能会填满无关的对话、文件内容和命令。这可能会降低性能，有时还会分散 Claude 的注意力。在任务之间频繁使用 `/clear` 命令来重置上下文窗口。

### g. 为复杂工作流程使用清单和草稿纸

对于具有多个步骤或需要详尽解决方案的大型任务——如代码迁移、修复大量 lint 错误或运行复杂构建脚本——通过让 Claude 使用 Markdown 文件（甚至是一个 GitHub 问题！）作为清单和工作草稿纸来提高性能：

例如，要修复大量 lint 问题，你可以执行以下操作：

1. **告诉 Claude 运行 lint 命令**，并将所有结果错误（包含文件名和行号）写入 Markdown 清单
2. **指示 Claude 逐个解决每个问题**，在勾选并移动到下一个之前进行修复和验证

### h. 将数据传入 Claude

有几种方法可以向 Claude 提供数据：

* **复制和粘贴**直接到你的提示词中（最常见的方法）
* **管道输入 Claude Code**（例如，`cat foo.txt | claude`），特别适用于日志、CSV 和大数据
* **告诉 Claude 拉取数据**，通过 bash 命令、MCP 工具或自定义斜杠命令
* **要求 Claude 阅读文件**或获取 URL（也适用于图像）

大多数会话涉及这些方法的组合。例如，你可以管道输入一个日志文件，然后告诉 Claude 使用工具拉取额外的上下文来调试日志。

## 5. 使用无头模式自动化你的基础设施

Claude Code 包含[无头模式](https://docs.anthropic.com/en/docs/agents-and-tools/claude-code/overview#automate-ci-and-infra-workflows)，用于 CI、预提交钩子、构建脚本和自动化等非交互式上下文。使用带有提示词的 `-p` 标志启用无头模式，并使用 `--output-format stream-json` 进行流式 JSON 输出。

请注意，无头模式不在会话之间持久化。你必须每次会话触发它。

### a. 使用 Claude 进行问题分诊

无头模式可以驱动由 GitHub 事件触发的自动化，例如在你的代码库中创建新问题时。例如，公开的 [Claude Code 代码库](https://github.com/anthropics/claude-code/blob/main/.github/actions/claude-issue-triage-action/action.yml) 使用 Claude 检查新到达的问题并分配适当的标签。

### b. 使用 Claude 作为 linter

Claude Code 可以提供超越传统 lint 工具检测的[主观代码审查](https://github.com/anthropics/claude-code-action/blob/main/action.yml)，识别如拼写错误、过时注释、误导性函数或变量名称等问题。

## 6. 通过多 Claude 工作流程提升级别

除了独立使用外，一些最强大的应用涉及并行运行多个 Claude 实例：

### a. 让一个 Claude 编写代码；使用另一个 Claude 进行验证

一种简单但有效的方法是让一个 Claude 编写代码，而另一个审查或测试它。类似于与多位工程师合作，有时拥有独立的上下文是有益的：

1. 使用 Claude 编写代码
2. 运行 `/clear` 或在另一个终端中启动第二个 Claude
3. 让第二个 Claude 审查第一个 Claude 的工作
4. 启动另一个 Claude（或再次 `/clear`）以阅读代码和审查反馈
5. 让此 Claude 根据反馈编辑代码

你可以对测试做类似的事情：让一个 Claude 编写测试，然后让另一个 Claude 编写代码以使测试通过。你甚至可以让你的 Claude 实例通过给它们分别的工作草稿纸并告诉它们哪个写入、哪个读取来相互通信。

这种分离通常比让单个 Claude 处理所有事情产生更好的结果。

### b. 拥有代码库的多个检出

而不是等待 Claude 完成每一步，Anthropic 的许多工程师这样做：

1. **在单独的文件夹中创建 3-4 个 git 检出**
2. **在单独的终端标签页中打开每个文件夹**
3. **在每个文件夹中启动 Claude**，执行不同的任务
4. **循环检查**进度并批准/拒绝权限请求

### c. 使用 git worktrees

这种方法在多个独立任务中表现出色，提供了比多个检出更轻量的替代方案。Git worktrees 允许你将同一代码库的多个分支检出的到单独的目录中。每个 worktree 拥有自己的带有隔离文件的工作目录，同时共享相同的 Git 历史和 reflog。

使用 git worktrees 使你能同时在项目的不同部分上运行多个 Claude 会话，每个专注于其自己的独立任务。例如，你可能有一个 Claude 正在重构你的身份验证系统，而另一个正在构建一个完全不相关的数据可视化组件。由于任务不重叠，每个 Claude 可以全速工作，无需等待其他更改或处理合并冲突：

1. **创建 worktrees**：`git worktree add ../project-feature-a feature-a`
2. **在每个 worktree 中启动 Claude**：`cd ../project-feature-a && claude`
3. **根据需要创建额外的 worktrees**（在新终端标签页中重复步骤 1-2）

一些提示：

* 使用一致的命名约定
* 每个 worktree 维护一个终端标签页
* 如果你在 Mac 上使用 iTerm2，[设置通知](https://docs.anthropic.com/en/docs/agents-and-tools/claude-code/overview#notification-setup)以便在 Claude 需要关注时提醒
* 为不同的 worktrees 使用单独的 IDE 窗口
* 完成后清理：`git worktree remove ../project-feature-a`

### d. 使用带有自定义测试框架的无头模式

`claude -p`（无头模式）将 Claude Code 以编程方式集成到更大的工作流程中，同时利用其内置工具和系统提示词。使用无头模式有两种主要模式：

1. **扇出**处理大型迁移或分析（例如，分析数百个日志中的情感或分析数千个 CSV）：

1. 让 Claude 编写一个脚本来生成任务列表。例如，生成一个需要从框架 A 迁移到框架 B 的 2k 个文件的列表。
2. 循环遍历任务，为每个任务以编程方式调用 Claude，并给它一个任务及一组它可以使用工具。例如：`claude -p “将 foo.py 从 React 迁移到 Vue。当你完成时，如果成功必须返回字符串 OK，如果任务失败则返回 FAIL。” --allowedTools Edit Bash(git commit:*)`
3. 多次运行脚本并优化你的提示词以获得所需结果。

2. **管道**将 Claude 集成到现有的数据/处理管道中：

1. 调用 `claude -p “<你的提示词>” --json | your_command`，其中 `your_command` 是你处理管道的下一步
2. 就是这样！JSON 输出（可选）可以帮助提供结构，以便于自动化处理。

对于这两种用例，使用 `--verbose` 标志调试 Claude 调用会有所帮助。我们通常建议在生产中关闭详细模式以获得更干净的输出。

你在使用 Claude Code 时有什么技巧和最佳实践？标记 @AnthropicAI，让我们看看你在构建什么！

## 致谢

由 Boris Cherny 撰写。这项工作借鉴了更广泛的 Claude Code 用户社区的最佳实践，他们的创意方法和工作流程继续启发我们。特别感谢 Daisy Hollman, Ashwin Bhat, Cat Wu, Sid Bidasaria, Cal Rueb, N.T.A., Barry Zhang, Drew Hodun 以及许多其他 Anthropic 工程师，他们宝贵的见解和关于 Claude Code 的实际经验帮助塑造了这些建议。
