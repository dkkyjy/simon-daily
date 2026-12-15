OpenAI Get "https://api.openai.com/v1/models": dial tcp 75.126.135.131:443: i/o timeout
# 在 Claude 开发者平台上引入高级工具使用功能

**日期：** 2025-11-24 00:00 UTC
**链接：** https://www.anthropic.com/research/advanced-tool-use

---

### 01 工具搜索工具

AI 智能体（Agents）的未来，是模型能够无缝地跨数百甚至数千种工具进行协作。想象一下一个 IDE 助手，它整合了 Git 操作、文件处理、包管理器、测试框架和部署流水线；或者一个运营协调员，它同时连接 Slack、GitHub、Google Drive、Jira、公司数据库以及数十个 MCP 服务器。

为了[构建高效的智能体](https://www.anthropic.com/research/building-effective-agents)，它们需要在不预先将所有定义塞入上下文的情况下，处理无限的工具库。我们在关于使用 [MCP 进行代码执行](https://www.anthropic.com/engineering/code-execution-with-mcp) 的博客文章中讨论了工具结果和定义有时会在智能体读取请求之前消耗 50,000+ 个 token。智能体应当按需发现和加载工具，仅保留与当前任务相关的内容。

智能体还需要具备从代码中调用工具的能力。当使用自然语言进行工具调用时，每次调用都需要一次完整的推理过程，并且无论中间结果是否有用，它们都会堆积在上下文中。代码是编排逻辑（如循环、条件判断和数据转换）的自然选择。智能体需要灵活性，以便根据任务在代码执行和推理之间做出选择。

此外，智能体还需要从示例中学习正确的工具用法，而不仅仅是依赖模式定义。JSON 模式定义了结构上的有效性，但无法表达使用模式：何时包含可选参数、哪些组合是合理的，或者您的 API 期望什么约定。

今天，我们发布了三项使这一切成为可能的功能：

* **工具搜索工具（Tool Search Tool）**，允许 Claude 使用搜索工具来访问数千种工具，而无需消耗其上下文窗口
* **程序化工具调用（Programmatic Tool Calling）**，允许 Claude 在代码执行环境中调用工具，从而减少对模型上下文窗口的影响
* **工具使用示例（Tool Use Examples）**，提供了一种通用标准，用于演示如何有效使用给定的工具

在内部测试中，我们发现这些功能帮助我们构建了在常规工具使用模式下无法实现的事物。例如，**[Claude for Excel](https://www.claude.com/claude-for-excel)** 使用程序化工具调用读取和修改包含数千行数据的电子表格，而不会使模型的上下文窗口过载。

根据我们的经验，我们相信这些功能为利用 Claude 构建更多可能性打开了大门。

## 工具搜索工具

### 挑战

MCP 工具定义提供了重要的上下文，但随着更多服务器的连接，这些 token 数量会累积。考虑一个由五个服务器组成的设置：

* GitHub：35 个工具（约 26K tokens）
* Slack：11 个工具（约 21K tokens）
* Sentry：5 个工具（约 3K tokens）
* Grafana：5 个工具（约 3K tokens）
* Splunk：2 个工具（约 2K tokens）

在对话甚至开始之前，这 58 个工具就消耗了大约 55K tokens。如果添加更多服务器，如 Jira（仅它本身就使用约 17K tokens），您很快就会接近 100K+ 的 token 开销。在 Anthropic，我们看到工具定义在优化前曾消耗 134K tokens。

但 token 成本并非唯一问题。最常见的失败原因是错误的工具选择和错误的参数，特别是当工具有相似名称时，例如 `notification-send-user` 与 `notification-send-channel`。

### 我们的解决方案

工具搜索工具不会预先加载所有工具定义，而是按需发现工具。Claude 只能看到当前任务实际需要的工具。

与传统方法保留 122,800 tokens 上下文相比，工具搜索工具保留了 191,300 tokens 的上下文。

传统方法：

* 预先加载所有工具定义（50+ 个 MCP 工具约 72K tokens）
* 对话历史和系统提示词争夺剩余空间
* 在开始任何工作之前的总上下文消耗：约 77K tokens

使用工具搜索工具：

* 仅预先加载工具搜索工具（约 500 tokens）
* 按需发现工具（3-5 个相关工具，约 3K tokens）
* 总上下文消耗：约 8.7K tokens，保留了 95% 的上下文窗口

这代表了在保持完整工具库访问权限的同时，token 使用量减少了 85%。内部测试显示，在处理大型工具库时，在 MCP 评估中准确性有显著提高。启用工具搜索工具后，Opus 4 从 49% 提高到 74%，Opus 4.5 从 79.5% 提高到 88.1%。

### 工具搜索工具的工作原理

工具搜索工具让 Claude 动态发现工具，而不是预先加载所有定义。您向 API 提供所有工具定义，但将工具标记为 `defer_loading: true` 以使它们可按需发现。延迟加载的工具最初不会加载到 Claude 的上下文中。Claude 只能看到工具搜索工具本身以及任何标记为 `defer_loading: false` 的工具（您最关键、最常用的工具）。

当 Claude 需要特定功能时，它会搜索相关工具。工具搜索工具返回匹配工具的引用，这些引用会在 Claude 的上下文中扩展为完整定义。

例如，如果 Claude 需要与 GitHub 交互，它会搜索 "github"，只有 `github.createPullRequest` 和 `github.listIssues` 会被加载——而不是来自 Slack、Jira 和 Google Drive 的其他 50+ 个工具。

通过这种方式，Claude 可以访问您的完整工具库，同时只为实际需要的工具支付 token 成本。

**提示缓存说明：** 工具搜索工具不会破坏提示缓存，因为延迟加载的工具完全排除在初始提示之外。它们仅在 Claude 搜索它们之后才会添加到上下文中，因此您的系统提示词和核心工具定义保持可缓存状态。

**实现：**

复制

```
{
  "tools": [
    // 包含一个工具搜索工具（正则表达式、BM25 或自定义）
    {"type": "tool_search_tool_regex_20251119", "name": "tool_search_tool_regex"},

    // 标记工具以便按需发现
    {
      "name": "github.createPullRequest",
      "description": "Create a pull request",
      "input_schema": {...},
      "defer_loading": true
    }
    // ... 数百个更多标记为 defer_loading: true 的延迟加载工具
  ]
}
```

对于 MCP 服务器，您可以延迟加载整个服务器，同时保持特定高频使用工具已加载：

复制

```
{
  "type": "mcp_toolset",
  "mcp_server_name": "google-drive",
  "default_config": {"defer_loading": true}, # 延迟加载整个服务器
  "configs": {
    "search_files": {
"defer_loading": false
    }  // 保持最常用工具已加载
  }
}
```

Claude 开发者平台开箱即用地提供基于正则表达式和基于 BM25 的搜索工具，但您也可以使用嵌入或其他策略实现自定义搜索工具。

### 何时使用工具搜索工具

与任何架构决策一样，启用工具搜索工具涉及权衡。该功能在工具调用前添加了一个搜索步骤，因此当上下文节省和准确性提升超过额外延迟时，它能提供最佳的投资回报率。

**在以下情况下使用：**

* 工具定义消耗 >10K tokens
* 遇到工具选择准确性问题
* 构建具有多个服务器的 MCP 驱动系统
* 可用工具超过 10 个

**在以下情况下益处较少：**

* 小型工具库（<10 个工具）
* 所有工具在每次会话中都频繁使用
* 工具定义非常紧凑

## 程序化工具调用

### 挑战

随着工作流程变得更加复杂，传统工具调用会产生两个根本性问题：

* **中间结果导致的上下文污染**：当 Claude 分析一个 10MB 的日志文件以查找错误模式时，整个文件都会进入其上下文窗口，即使 Claude 只需要错误频率的摘要。当跨多个表获取客户数据时，无论相关性如何，每条记录都会累积在上下文中。这些中间结果消耗大量 token 预算，并可能将重要信息完全挤出上下文窗口。
* **推理开销和手动综合**：每次工具调用都需要一次完整的模型推理过程。在接收到结果后，Claude 必须“目视”数据以提取相关信息，推理各部分如何组合，并决定下一步做什么——全部通过自然语言处理完成。一个涉及五个工具的工作流程意味着五次推理过程，加上 Claude 解析每个结果、比较数值和综合结论。这既缓慢又容易出错。

### 我们的解决方案

程序化工具调用使 Claude 能够通过代码而非单独的 API 往返来编排工具。Claude 不再一次请求一个工具并将每个结果返回到其上下文中，而是编写代码来调用多个工具，处理它们的输出，并控制哪些信息实际进入其上下文窗口。

Claude 擅长编写代码，通过让它用 Python 而非自然语言工具调用来表达编排逻辑，您可以获得更可靠、更精确的控制流。循环、条件判断、数据转换和错误处理在代码中都是显式的，而不是隐含在 Claude 的推理中。

#### 示例：预算合规性检查

考虑一个常见的业务任务：“哪些团队成员超出了他们第三季度的差旅预算？”

您有三个可用的工具：

* `get_team_members(department)` - 返回带有 ID 和级别的团队成员列表
* `get_expenses(user_id, quarter)` - 返回用户的费用明细
* `get_budget_by_level(level)` - 返回员工级别的预算限制

**传统方法**：

* 获取团队成员 → 20 人
* 对于每个人，获取他们的第三季度费用 → 20 次工具调用，每次返回 50-100 条明细（航班、酒店、餐饮、收据）
* 按员工级别获取预算限制
* 所有这些都进入 Claude 的上下文：2,000+ 条费用明细（50 KB+）
* Claude 手动计算每个人的费用，查找他们的预算，将费用与预算限制进行比较
* 更多的模型往返，显著的上下文消耗

**使用程序化工具调用**：

而不是每个工具结果返回给 Claude，Claude 编写一个 Python 脚本来编排整个工作流程。该脚本在代码执行工具（一个沙盒环境）中运行，当它需要来自您工具的结果时暂停。当您通过 API 返回工具结果时，它们由脚本处理，而不是被模型消耗。脚本继续执行，Claude 只看到最终输出。

程序化工具调用使 Claude 能够通过代码而非单独的 API 往返来编排工具，从而允许并行工具执行。

以下是 Claude 针对预算合规性任务的编排代码示例：

复制

```
team = await get_team_members("engineering")

# 获取每个唯一级别的预算
levels = list(set(m["level"] for m in team))
budget_results = await asyncio.gather(*[
    get_budget_by_level(level) for level in levels
])

# 创建查找字典：{"junior": budget1, "senior": budget2, ...}
budgets = {level: budget for level, budget in zip(levels, budget_results)}

# 并行获取所有费用
expenses = await asyncio.gather(*[
    get_expenses(m["id"], "Q3") for m in team
])

# 找出超出差旅预算的员工
exceeded = []
for member, exp in zip(team, expenses):
    budget = budgets[member["level"]]
    total = sum(e["amount"] for e in exp)
    if total > budget["travel_limit"]:
        exceeded.append({
            "name": member["name"],
            "spent": total,
            "limit": budget["travel_limit"]
        })

print(json.dumps(exceeded))
```

Claude 的上下文仅接收最终结果：超出预算的两到三个人。2,000+ 条明细、中间总和以及预算查找不会影响 Claude 的上下文，将消耗量从 200KB 的原始费用数据减少到仅 1KB 的结果。

效率提升是巨大的：

* **Token 节省**：通过将中间结果排除在 Claude 的上下文之外，程序化工具调用（PTC）大幅减少了 token 消耗。在复杂研究任务中，平均使用量从 43,588 个 token 降至 27,297 个，减少了 37%。
* **降低延迟**：每次 API 往返都需要模型推理（数百毫秒到数秒）。当 Claude 在单个代码块中编排 20+ 次工具调用时，您消除了 19+ 次推理过程。API 处理工具执行，而无需每次都返回给模型。
* **提高准确性**：通过编写显式的编排逻辑，Claude 比在自然语言中处理多个工具结果时犯更少的错误。内部知识检索从 25.6% 提高到 28.5%；[GIA 基准测试](https://arxiv.org/abs/2311.12983) 从 46.5% 提高到 51.2%。

生产工作流涉及杂乱的数据、条件逻辑和需要扩展的操作。程序化工具调用让 Claude 以编程方式处理这种复杂性，同时将其重点放在可操作的结果上，而不是原始数据处理上。

### 程序化工具调用的工作原理

#### 1. 将工具标记为可从代码调用

将 `code_execution` 添加到工具中，并设置 `allowed_callers` 以选择加入程序化执行的工具：

复制

```
{
  "tools": [
    {
      "type": "code_execution_20250825",
      "name": "code_execution"
    },
    {
      "name": "get_team_members",
      "description": "Get all members of a department...",
      "input_schema": {...},
      "allowed_callers": ["code_execution_20250825"] # 选择加入程序化工具调用
    },
    {
      "name": "get_expenses",
 	...
    },
    {
      "name": "get_budget_by_level",
	...
    }
  ]
}
```

API 将这些工具定义转换为 Claude 可以调用的 Python 函数。

#### 2. Claude 编写编排代码

而不是逐个请求工具，Claude 生成 Python 代码：

复制

```
{
  "type": "server_tool_use",
  "id": "srvtoolu_abc",
  "name": "code_execution",
  "input": {
    "code": "team = get_team_members('engineering')\n..." # 上面的代码示例
  }
}
```

#### 3. 工具执行而不触及 Claude 的上下文

当代码调用 `get_expenses()` 时，您会收到一个带有 `caller` 字段的工具请求：

复制

```
{
  "type": "tool_use",
  "id": "toolu_xyz",
  "name": "get_expenses",
  "input": {"user_id": "emp_123", "quarter": "Q3"},
  "caller": {
    "type": "code_execution_20250825",
    "tool_id": "srvtoolu_abc"
  }
}
```

您提供结果，该结果在代码执行环境中处理，而不是在 Claude 的上下文中。对于代码中的每个工具调用，这个请求-响应循环都会重复。

#### 4. 只有最终输出进入上下文

当代码运行完毕时，只有代码的结果返回给 Claude：

复制

```
{
  "type": "code_execution_tool_result",
  "tool_use_id": "srvtoolu_abc",
  "content": {
    "stdout": "[{\"name\": \"Alice\", \"spent\": 12500, \"limit\": 10000}...]"
  }
}
```

这是 Claude 看到的全部内容，而不是过程中处理的 2000+ 条费用明细。

### 何时使用程序化工具调用

程序化工具调用为您的工作流添加了一个代码执行步骤。当 token 节省、延迟改善和准确性提升显著时，这种额外的开销才值得。

**在以下情况下益处最大：**

* 处理大型数据集，您只需要聚合或摘要
* 运行具有三个或更多依赖工具调用的多步骤工作流
* 在 Claude 看到之前过滤、排序或转换工具结果
* 处理中间数据不应影响 Claude 推理的任务
* 跨许多项目运行并行操作（例如检查 50 个端点）

**在以下情况下益处较少：**

* 进行简单的单工具调用
* 处理 Claude 应该看到并推理所有中间结果的任务
* 运行具有小响应的快速查找

## 工具使用示例

### 挑战

JSON Schema 擅长定义结构——类型、必填字段、允许的枚举——但它无法表达使用模式：何时包含可选参数、哪些组合是合理的，或者您的 API 期望什么约定。

考虑一个支持工单 API：

复制

```
{
  "name": "create_ticket",
  "input_schema": {
    "properties": {
      "title": {"type": "string"},
      "priority": {"enum": ["low", "medium", "high", "critical"]},
      "labels": {"type": "array", "items": {"type": "string"}},
      "reporter": {
        "type": "object",
        "properties": {
          "id": {"type": "string"},
          "name": {"type": "string"},
          "contact": {
            "type": "object",
            "properties": {
              "email": {"type": "string"},
              "phone": {"type": "string"}
            }
          }
        }
      },
      "due_date": {"type": "string"},
      "escalation": {
        "type": "object",
        "properties": {
          "level": {"type": "integer"},
          "notify_manager": {"type": "boolean"},
          "sla_hours": {"type": "integer"}
        }
      }
    },
    "required": ["title"]
  }
}
```

该模式定义了什么是有效的，但留下了关键问题未回答：

* **格式歧义**：`due_date` 应使用 "2024-11-06"、"Nov 6, 2024" 还是 "2024-11-06T00:00:00Z"？
* **ID 约定**：`reporter.id` 是 UUID、"USR-12345" 还是仅仅是 "12345"？
* **嵌套结构使用**：Claude 何时应填充 `reporter.contact`？
* **参数相关性**：`escalation.level` 和 `escalation.sla_hours` 与优先级有何关系？

这些歧义可能导致格式错误的工具调用和不一致的参数使用。

### 我们的解决方案

工具使用示例允许您在工具定义中直接提供示例工具调用。而不是仅依赖模式，您向 Claude 展示具体的使用模式：

复制

```
{
    "name": "create_ticket",
    "input_schema": { /* 与上述相同的模式 */ },
    "input_examples": [
      {
        "title": "Login page returns 500 error",
        "priority": "critical",
        "labels": ["bug", "authentication", "production"],
        "reporter": {
          "id": "USR-12345",
          "name": "Jane Smith",
          "contact": {
            "email": "jane@acme.com",
            "phone": "+1-555-0123"
          }
        },
        "due_date": "2024-11-06",
        "escalation": {
          "level": 2,
          "notify_manager": true,
          "sla_hours": 4
        }
      },
      {
        "title": "Add dark mode support",
        "labels": ["feature-request", "ui"],
        "reporter": {
          "id": "USR-67890",
          "name": "Alex Chen"
        }
      },
      {
        "title": "Update API documentation"
      }
    ]
  }
```

从这三个示例中，Claude 学习到：

* **格式约定**：日期使用 YYYY-MM-DD，用户 ID 遵循 USR-XXXXX，标签使用 kebab-case
* **嵌套结构模式**：如何构建带有嵌套 contact 对象的 reporter 对象
* **可选参数相关性**：严重错误具有完整的联系信息 + 具有严格 SLA 的升级；功能请求有报告者但没有联系信息/升级；内部任务只有标题

在我们自己的内部测试中，工具使用示例将复杂参数处理的准确性从 72% 提高到了 90%。

### 何时使用工具使用示例

工具使用示例会向您的工具定义添加 token，因此当准确性提升超过额外成本时，它们最有价值。

**在以下情况下益处最大：**

* 复杂的嵌套结构，其中有效的 JSON 并不意味着正确的使用
* 具有许多可选参数且包含模式很重要的工具
* 具有模式中未捕获的领域特定约定的 API
* 相似工具，其中示例澄清了使用哪一个（例如 `create_ticket` 与 `create_incident`）

**在以下情况下益处较少：**

* 具有明显用法的简单单参数工具
* Claude 已经理解的标准格式，如 URL 或电子邮件
* 由 JSON Schema 约束更好地处理的验证问题

## 最佳实践

构建采取现实世界行动的智能体意味着同时处理规模、复杂性和精度。这三项功能协同工作，以解决工具使用工作流中的不同瓶颈。以下是如何有效组合它们。

### 战略性地分层功能

并非每个智能体都需要为给定任务使用所有三项功能。从您最大的瓶颈开始：

* 工具定义导致的上下文膨胀 → 工具搜索工具
* 大型中间结果污染上下文 → 程序化工具调用
* 参数错误和格式错误的调用 → 工具使用示例

这种集中的方法使您能够解决限制智能体性能的具体约束，而不是预先增加复杂性。

然后根据需要分层添加其他功能。它们是互补的：工具搜索工具确保找到正确的工具，程序化工具调用确保高效执行，工具使用示例确保正确调用。

### 为更好的发现设置工具搜索工具

工具搜索匹配名称和描述，因此清晰、描述性的定义可以提高发现准确性。

复制

```
// 好
{
    "name": "search_customer_orders",
    "description": "Search for customer orders by date range, status, or total amount. Returns order details including items, shipping, and payment info."
}

// 坏
{
    "name": "query_db_orders",
    "description": "Execute order query"
}
```

添加系统提示词指导，让 Claude 知道有哪些可用工具：

复制

```
You have access to tools for Slack messaging, Google Drive file management, 
Jira ticket tracking, and GitHub repository operations. Use the tool search 
to find specific capabilities.
```

保持您最常用的三到五个工具始终加载，延迟加载其余部分。这在常见操作的即时访问与其他内容的按需发现之间取得平衡。

### 为正确执行设置程序化工具调用

由于 Claude 编写代码来解析工具输出，请清晰地记录返回格式。这有助于 Claude 编写正确的解析逻辑：

复制

```
{
    "name": "get_orders",
    "description": "Retrieve orders for a customer.
Returns:
    List of order objects, each containing:
    - id (str): Order identifier
    - total (float): Order total in USD
    - status (str): One of 'pending', 'shipped', 'delivered'
    - items (list): Array of {sku, quantity, price}
    - created_at (str): ISO 8601 timestamp"
}
```

见下文，选择加入受益于程序化编排的工具：

* 可以并行运行的工具（独立操作）
* 安全重试的操作（幂等）

### 为参数准确性设置工具使用示例

为行为清晰度制作示例：

* 使用真实数据（真实城市名称、合理的价格，而不是 "string" 或 "value"）
* 展示多样性，包括最小、部分和完整规范模式
* 保持简洁：每个工具 1-5 个示例
* 专注于歧义（仅在正确用法不能从模式中明显看出时添加示例）

## 入门

这些功能处于测试版状态。要启用它们，请添加测试版标头并包含您需要的工具：

复制

```
client.beta.messages.create(
    betas=["advanced-tool-use-2025-11-20"],
    model="claude-sonnet-4-5-20250929",
    max_tokens=4096,
    tools=[
        {"type": "tool_search_tool_regex_20251119", "name": "tool_search_tool_regex"},
        {"type": "code_execution_20250825", "name": "code_execution"},
        # 带有 defer_loading, allowed_callers 和 input_examples 的工具
    ]
)
```

有关详细的 API 文档和 SDK 示例，请参阅我们的：

* 工具搜索工具的[文档](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool)和[食谱](https://github.com/anthropics/claude-cookbooks/blob/main/tool_use/tool_search_with_embeddings.ipynb)
* 程序化工具调用的[文档](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling)和[食谱](https://github.com/anthropics/claude-cookbooks/blob/main/tool_use/programmatic_tool_calling_ptc.ipynb)
* 工具使用示例的[文档](https://platform.claude.com/docs/en/agents-and-tools/tool-use/implement-tool-use#providing-tool-use-examples)

这些功能将工具使用从简单的函数调用转向智能编排。随着智能体处理跨越数十种工具和大型数据集的更复杂工作流，动态发现、高效执行和可靠调用变得至关重要。

我们很高兴看到您构建的内容。

## 致谢

由 Bin Wu 撰写，Adam Jones、Artur Renault、Henry Tay、Jake Noble、Noah Picard、Sam Jiang 和 Claude 开发者平台团队做出了贡献。这项工作建立在 Chris Gorgolewski、Daniel Jiang、Jeremy Fox 和 Mike Lambert 的基础研究之上。我们还从整个 AI 生态系统中汲取灵感，包括 [Joel Pobar 的 LLMVM](https://github.com/9600dev/llmvm)、[Cloudflare 的代码模式](https://blog.cloudflare.com/code-mode/) 和 [作为 MCP 的代码执行](https://www.anthropic.com/engineering/code-execution-with-mcp)。特别感谢 Andy Schumeister、Hamish Kerr、Keir Bradwell、Matt Bleifer 和 Molly Vorwerck 的支持。
