# 在 Gemini API 中引入对话中途指令

**日期：** 2026-12-03 18:00 UTC
**链接：** https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/
**标签：** Developer tools, AI

---

> *摘要：对话中途指令和工具变更预览*

# 在 Gemini API 中引入对话中途指令

2026年12月3日

|

* [x.com](https://twitter.com/intent/tweet?text=Introducing%20mid-conversation%20instructions%20in%20the%20Gemini%20API%20%40google&url=https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/)
* [Facebook](https://www.facebook.com/sharer/sharer.php?caption=Introducing%20mid-conversation%20instructions%20in%20the%20Gemini%20API&u=https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/)
* [LinkedIn](https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/&title=Introducing%20mid-conversation%20instructions%20in%20the%20Gemini%20API)
* [邮件](mailto:?subject=Introducing%20mid-conversation%20instructions%20in%20the%20Gemini%20API&body=Check out this article on the Keyword:%0A%0AIntroducing%20mid-conversation%20instructions%20in%20the%20Gemini%20API%0A%0AUpdate system instructions and tools mid-conversation while preserving your prompt cache.%0A%0Ahttps://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/)
* 复制链接

开发者现在可以在对话中途更新系统指令或工具，同时保持提示缓存完整。

---

Trey Nguyen

Gemini API 产品经理

Daniel Kyme

Google Cloud 产品经理

分享

* [x.com](https://twitter.com/intent/tweet?text=Introducing%20mid-conversation%20instructions%20in%20the%20Gemini%20API%20%40google&url=https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/)
* [Facebook](https://www.facebook.com/sharer/sharer.php?caption=Introducing%20mid-conversation%20instructions%20in%20the%20Gemini%20API&u=https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/)
* [LinkedIn](https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/&title=Introducing%20mid-conversation%20instructions%20in%20the%20Gemini%20API)
* [邮件](mailto:?subject=Introducing%20mid-conversation%20instructions%20in%20the%20Gemini%20API&body=Check out this article on the Keyword:%0A%0AIntroducing%20mid-conversation%20instructions%20in%20the%20Gemini%20API%0A%0AUpdate system instructions and tools mid-conversation while preserving your prompt cache.%0A%0Ahttps://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/)
* 复制链接

---

您的浏览器不支持音频元素。

收听文章

[[时长]] 分钟

此内容由 Google AI 生成。生成式 AI 处于实验阶段

语音

速度

语音

速度
0.75倍
1倍
1.5倍
2倍

今天，对话中途的系统指令和工具变更已在 [Gemini API](https://aistudio.google.com/docs/mid-conversation-instructions) 中通过 [Interactions API](https://aistudio.google.com/docs/interactions-overview) 提供预览。这使代理能够在会话中途适应新规则和新工具，而无需重新阅读整个对话或增加成本。

长时间运行的代理通常跨越数十轮甚至数百轮对话。在此过程中，规则、权限和可用工具会发生变化。到目前为止，您无法在不使缓存失效的情况下向模型提供新的系统指令或更新工具。

开发者通常依赖两种变通方法：

* **将指令放入用户消息中：** 为了保留缓存，您可以将新的系统指令作为用户消息发送。这些指令的权重不如顶层系统指令，并且允许用户尝试模仿它们。
* **重写系统指令或工具：** 重写系统指令或更改工具会使提示缓存失效。模型会重新处理整个对话历史，增加成本和延迟。

Interactions API 现在允许您在任何一轮发送包含系统指令或工具变更的 `system_input` 步骤。它具有与顶层系统指令相同的权威性，并优先于用户消息，同时较早的轮次仍保持缓存状态。

## 工作原理

要在对话中途发送指令，请在 `previous_interaction_id` 中传入上一轮的 ID，并在输入数组中将 `system_input` 步骤直接放在 `user_input` 之前。在各轮之间保持顶层 `system_instruction` 不变，以便提示前缀在缓存中保持有效：

```
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
system_instruction = "You are an infrastructure troubleshooting assistant."

turn1 = client.interactions.create(
  model="gemini-4-neon",
  system_instruction=system_instruction,
  input="Latency just spiked on our service. What should I check first?",
)

turn2 = client.interactions.create(
  model="gemini-4-neon",
  previous_interaction_id=turn1.id,
  system_instruction=system_instruction,
  input=[
    {
      "type": "system_input",
      "content": [
        {
          "type": "text",
          "text": (
            "A production deployment freeze is now active. "
            "Recommend read-only diagnostics and do not allow further rollouts."
          ),
        }
      ],
    },
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "Give me the command to deploy a new release.",
        }
      ],
    },
  ],
)
print(turn2.output_text)
```

每个 `system_input` 都会作为独立步骤附加到对话历史中，并在整个会话期间与顶层 `system_instruction` 一起保持活跃。涵盖不同主题的规则会同时生效。当较新的 `system_input` 与较早的指令冲突时，模型会优先采用最新的指令。

当您使用 `client.interactions.get(id=turn2.id)` 检索交互时，每个 `system_input` 步骤都会按顺序出现在 `user_input` 和 `model_output` 旁边，使得多轮代理跟踪易于审计和调试：

```
{
  "steps": [
    {
      "type": "system_input",
      "content": [
        {
          "type": "text",
          "text": "A production deployment freeze is now active. Recommend read-only diagnostics and do not allow further rollouts."
        }
      ]
    },
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "Give me the command to deploy a new release."
        }
      ]
    },
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "A production deployment freeze is active, so we can't release. Here are some checks you can run..."
        }
      ]
    }
  ]
}
```

由于 `system_input` 附加在当前轮次的边界处，所有前面的 token 在各轮之间保持不变，并复用提示缓存。您可以在每轮中发送一个 `system_input` 步骤，直接放在 `user_input` 之前，包含文本内容、工具更新或两者兼有。

## 对话中途工具更新的工作原理

工具声明位于提示的开头，因此在轮次之间更改顶层工具列表会破坏提示缓存。使用 `system_input`，我们建议您在每一轮都保留相同的顶层工具列表，并使用 `added_tools` 和 `removed_tools` 来更新模型在会话演进过程中可以调用的函数。目前仅支持通过 `added_tools` 和 `removed_tools` 更新函数工具，不支持 MCP 服务器工具。

在此示例中，支持代理从 `get_store_hours` 和 `issue_refund` 开始。在下一轮中，应用程序移除 `issue_refund` 并添加 `create_escalation_ticket`，同时保持顶层 `tools` 列表不变：

```
from google import genai
client = genai.Client(http_options={"api_version": "v1beta"})
tools = [
  {
    "type": "function",
    "name": "get_store_hours",
    "description": "Look up opening hours for a store.",
    "parameters": {
      "type": "object",
      "properties": {"store_id": {"type": "string"}},
      "required": ["store_id"],
    },
  },
  {
    "type": "function",
    "name": "issue_refund",
    "description": "Refund an order.",
    "parameters": {
      "type": "object",
      "properties": {"order_id": {"type": "string"}},
      "required": ["order_id"],
    },
  },
]
turn1 = client.interactions.create(
  model="gemini-4-neon",
  input="Hi, I have a question about my order.",
  tools=tools,
)
turn2 = client.interactions.create(
  model="gemini-4-neon",
  previous_interaction_id=turn1.id,
  tools=tools,
  input=[
    {
      "type": "system_input",
      "content": [
        {
          "type": "text",
          "text": (
            "This account is under billing review. Explain "
            "that refunds are paused and offer to escalate."
          ),
        }
      ],
      "removed_tools": [{"type": "function", "name": "issue_refund"}],
      "added_tools": [
        {
          "type": "function",
          "name": "create_escalation_ticket",
          "description": "Escalate a billing review issue to support.",
          "parameters": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
          },
        }
      ],
    },
    {
      "type": "user_input",
      "content": [{"type": "text", "text": "Refund order 12345."}],
    },
  ],
)
print(turn2.output_text)
```

工具更新会持续生效，直到后续的 `system_input` 更改它们。当单个步骤同时包含这两个字段时，API 会先处理 `removed_tools`，再处理 `added_tools`，允许您就地替换工具定义。在移除工具时添加简短的文本说明，也可以为模型提供上下文，解释为什么某个操作不可用。

请注意，`system_input`、`added_tools` 和 `removed_tools` 用于引导模型行为并作为编排控制。您的应用程序仍应在后端执行每个函数调用之前对其进行授权，并将不受信任的外部内容或最终用户内容排除在 `system_input` 之外。

## 如何使用

**会话相关的约束：** 应用对话中途发现的规则，例如工作区设置、账户权限或支出限制。

**长期指令强化：** 随着上下文的增加，在多轮会话的深入阶段重新强调关键的格式、语气或政策规则。

**动态权限和模式切换：** 在身份验证或计划批准后启用写入或账户操作工具，并在返回只读审查时移除它们。

**实时操作变更：** 当下游依赖项离线时，在会话中途禁用工具并更新指导，然后在服务恢复后恢复它们。

**大型工具目录：** 从少量工具开始，随着任务需要添加更多工具，无需预先声明所有工具或破坏缓存。

## 定价和支持模型的工作原理

对话中途的系统指令不收取额外费用。system_input 步骤中的 token 按照您调用的模型的标准输入 token 费率计费。当规则或工具变更时，较早的轮次仍可享受缓存 token 费率。

对话中途的系统指令在 Interactions API 中面向所有 Gemini 4 模型提供公开预览（通过 v1beta 端点），在 Gemini API 中可用。对 Gemini 企业代理平台的支持即将推出。

今天就开始，阅读文档，比较 Gemini 模型以找到适合您工作负载的正确 Gemini 4 模型，并加入 AI 开发者论坛的讨论。

发布于：

## 相关故事

[人工智能

### 我们在 2026 年 11 月宣布的最新 AI 新闻

作者：
Google 团队新闻](https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-november-2026/)
[Gemini App

### 3 个 Gemini 节日趋势——以及可以尝试的提示

作者：
Sarah Armstrong](https://blog.google/innovation-and-ai/products/gemini-app/holiday-trends-tips-prompts-2026/)
[Gemini 模型

### 介绍 Gemini 4 Live 和 Gemini 4 Live Translate

作者：
Bo Li
&
Evan Crew](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/)
[Gemini 模型

### 看看 14 位开发者使用 Gemini 4 模型制作了哪些作品

作者：
Lindsay Schneider](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-builders-projects/)
[Android

### Android 17 12 月发布的 4 项新更新

作者：
Bjørn Kilburn](https://blog.google/products-and-platforms/platforms/android/android-17-december-2026-release/)
[开发者工具

### 代理如何重塑软件工程

作者：
Google 团队新闻](https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/)
