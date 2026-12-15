OpenAI Get "https://api.openai.com/v1/models": dial tcp 59.188.250.54:443: i/o timeout
# 结合 MCP 进行代码执行：构建更高效的智能体

**日期：** 2025-11-04 00:00 UTC
**链接：** https://www.anthropic.com/research/code-execution-with-mcp

---

### 01 工具导致的过量令牌消耗使智能体效率降低

[模型上下文协议 (MCP)](https://modelcontextprotocol.io/) 是连接 AI 智能体与外部系统的开放标准。传统上，将智能体连接到工具和数据需要为每一对组合进行自定义集成，这造成了碎片化和重复劳动，使得构建真正互联的系统难以规模化。MCP 提供了一种通用协议——开发者只需在智能体中实现一次 MCP，即可解锁整个集成生态系统。

自 2024 年 11 月推出 MCP 以来，其采用速度非常快：社区已构建了数千个 [MCP 服务器](https://github.com/modelcontextprotocol/servers)，所有主流编程语言都有可用的 [SDK](https://modelcontextprotocol.io/docs/sdk)，行业也已将 MCP 采纳为连接智能体与工具及数据的既定标准。

如今，开发者通常构建的智能体可以访问来自数十个 MCP 服务器的数百或数千个工具。然而，随着连接工具数量的增加，预先加载所有工具定义并通过上下文窗口传递中间结果会拖慢智能体速度并增加成本。

在这篇博客中，我们将探讨代码执行如何使智能体更有效地与 MCP 服务器交互，从而在处理更多工具的同时使用更少的令牌。

## 工具导致的过量令牌消耗使智能体效率降低

随着 MCP 使用规模的扩大，有两种常见模式会增加智能体的成本和延迟：

1. 工具定义使上下文窗口过载；
2. 中间工具结果消耗额外的令牌。

### 1. 工具定义使上下文窗口过载

大多数 MCP 客户端预先将所有工具定义直接加载到上下文中，并使用直接的工具调用语法将其暴露给模型。这些工具定义可能如下所示：

复制

```
gdrive.getDocument
     描述：从 Google Drive 检索文档
     参数：
                documentId (必填, string): 要检索的文档 ID
                fields (可选, string): 要返回的具体字段
     返回值：包含标题、正文内容、元数据、权限等的文档对象
```

复制

```
salesforce.updateRecord
    描述：更新 Salesforce 中的记录
    参数：
               objectType (必填, string): Salesforce 对象类型 (Lead, Contact, Account 等)
               recordId (必填, string): 要更新的记录 ID
               data (必填, object): 包含新值的要更新字段
     返回值：带有确认信息的已更新记录对象
```

工具描述占用了更多的上下文窗口空间，增加了响应时间和成本。在智能体连接数千个工具的情况下，它们在读取请求之前需要处理数十万个令牌。

### 2. 中间工具结果消耗额外令牌

大多数 MCP 客户端允许模型直接调用 MCP 工具。例如，你可能会要求你的智能体：“从 Google Drive 下载我的会议记录并将其附加到 Salesforce 潜在客户中。”

模型会进行如下调用：

复制

```
工具调用：gdrive.getDocument(documentId: "abc123")
        → 返回 "讨论了第四季度目标...\n[完整记录文本]"
           (加载到模型上下文中)

工具调用：salesforce.updateRecord(
			objectType: "SalesMeeting",
			recordId: "00Q5f000001abcXYZ",
  			data: { "Notes": "讨论了第四季度目标...\n[完整记录文本展开]" }
		)
		(模型需要再次将完整记录写入上下文)
```

每个中间结果都必须通过模型。在这个例子中，完整的调用记录流动了两次。对于一场 2 小时的销售会议，这可能意味着需要额外处理 50,000 个令牌。更大的文档甚至可能超过上下文窗口限制，导致工作流中断。

对于大型文档或复杂数据结构，模型在工具调用之间复制数据时更容易出错。

MCP 客户端将工具定义加载到模型的上下文窗口中，并协调一个消息循环，其中每次工具调用和结果在操作之间都通过模型传递。

## 结合 MCP 的代码执行提高上下文效率

随着代码执行环境在智能体中变得越来越普遍，一种解决方案是将 MCP 服务器呈现为代码 API，而不是直接的工具调用。然后，智能体可以编写代码与 MCP 服务器进行交互。这种方法解决了上述两个挑战：智能体可以仅加载所需的工具，并在将结果传回模型之前在执行环境中处理数据。

实现这一目标的方法有很多。一种方法是从连接的 MCP 服务器生成所有可用工具的文件树。以下是使用 TypeScript 的一个实现示例：

复制

```
servers
├── google-drive
│   ├── getDocument.ts
│   ├── ... (其他工具)
│   └── index.ts
├── salesforce
│   ├── updateRecord.ts
│   ├── ... (其他工具)
│   └── index.ts
└── ... (其他服务器)
```

然后，每个工具对应一个文件，类似于：

复制

```
// ./servers/google-drive/getDocument.ts
import { callMCPTool } from "../../../client.js";

interface GetDocumentInput {
  documentId: string;
}

interface GetDocumentResponse {
  content: string;
}

/* 从 Google Drive 读取文档 */
export async function getDocument(input: GetDocumentInput): Promise<GetDocumentResponse> {
  return callMCPTool<GetDocumentResponse>('google_drive__get_document', input);
}
```

我们上面提到的从 Google Drive 到 Salesforce 的例子变成了如下代码：

复制

```
// 从 Google Docs 读取记录并添加到 Salesforce 潜在客户
import * as gdrive from './servers/google-drive';
import * as salesforce from './servers/salesforce';

const transcript = (await gdrive.getDocument({ documentId: 'abc123' })).content;
await salesforce.updateRecord({
  objectType: 'SalesMeeting',
  recordId: '00Q5f000001abcXYZ',
  data: { Notes: transcript }
});
```

智能体通过探索文件系统来发现工具：列出 `./servers/` 目录以找到可用的服务器（如 `google-drive` 和 `salesforce`），然后读取其需要的特定工具文件（如 `getDocument.ts` 和 `updateRecord.ts`）以理解每个工具的接口。这使得智能体仅加载当前任务所需的定义。这将令牌使用量从 150,000 个减少到 2,000 个——节省了 98.7% 的时间和成本**。**

Cloudflare [发布了类似的发现](https://blog.cloudflare.com/code-mode/)，将结合 MCP 的代码执行称为“代码模式”。核心见解是相同的：LLM 擅长编写代码，开发者应利用这一优势来构建能更高效地与 MCP 服务器交互的智能体。

## 结合 MCP 的代码执行的优势

结合 MCP 的代码执行使智能体能够通过按需加载工具、在数据到达模型之前过滤数据以及单步执行复杂逻辑来更高效地使用上下文。这种方法还具有状态管理和安全方面的优势。

### 渐进式披露

模型擅长导航文件系统。将工具作为文件系统中的代码呈现，允许模型按需读取工具定义，而不是预先全部读取。

或者，可以在服务器中添加一个 `search_tools` 工具来查找相关定义。例如，在处理上面提到的假设 Salesforce 服务器时，智能体搜索 "salesforce" 并仅加载当前任务所需的工具。在 `search_tools` 工具中包含一个详细程度参数，允许智能体选择所需的详细程度（例如仅名称、名称和描述，或包含模式定义的完整定义），也有助于智能体节省上下文并高效查找工具。

### 上下文高效的工具结果

在处理大型数据集时，智能体可以在返回结果之前通过代码进行过滤和转换。考虑获取一个包含 10,000 行的电子表格：

复制

```
// 无代码执行 - 所有行都流经上下文
工具调用：gdrive.getSheet(sheetId: 'abc123')
        → 返回 10,000 行到上下文中以手动过滤

// 有代码执行 - 在执行环境中过滤
const allRows = await gdrive.getSheet({ sheetId: 'abc123' });
const pendingOrders = allRows.filter(row => 
  row["Status"] === 'pending'
);
console.log(`找到 ${pendingOrders.length} 个待定订单`);
console.log(pendingOrders.slice(0, 5)); // 仅记录前 5 行以供审查
```

智能体看到的是五行而不是 10,000 行。类似的模式也适用于聚合、跨多个数据源的连接或提取特定字段——所有这些都无需使上下文窗口臃肿。

#### 更强大且上下文高效的控制流

循环、条件判断和错误处理可以通过熟悉的代码模式来完成，而不是链接单个工具调用。例如，如果你需要在 Slack 中接收部署通知，智能体可以编写：

复制

```
let found = false;
while (!found) {
  const messages = await slack.getChannelHistory({ channel: 'C123456' });
  found = messages.some(m => m.text.includes('deployment complete'));
  if (!found) await new Promise(r => setTimeout(r, 5000));
}
console.log('收到部署通知');
```

这种方法比通过智能体循环在 MCP 工具调用和睡眠命令之间交替切换更高效。

此外，能够编写出可执行的条件树也能节省“首字延迟”：智能体不必等待模型评估 if 语句，而是可以让代码执行环境来处理。

### 隐私保护操作

当智能体使用结合 MCP 的代码执行时，中间结果默认保留在执行环境中。这样，智能体只能看到你明确记录或返回的内容，意味着你不想与模型共享的数据可以在你的工作流中流动，而永远不会进入模型的上下文。

对于更敏感的工作负载，智能体框架可以自动对敏感数据进行令牌化。例如，想象你需要将客户联系信息从电子表格导入 Salesforce。智能体编写：

复制

```
const sheet = await gdrive.getSheet({ sheetId: 'abc123' });
for (const row of sheet.rows) {
  await salesforce.updateRecord({
    objectType: 'Lead',
    recordId: row.salesforceId,
    data: { 
      Email: row.email,
      Phone: row.phone,
      Name: row.name
    }
  });
}
console.log(`更新了 ${sheet.rows.length} 个潜在客户`);
```

MCP 客户端拦截数据并在其到达模型之前对 PII（个人身份信息）进行令牌化：

复制

```
// 如果智能体记录了 sheet.rows，它会看到：
[
  { salesforceId: '00Q...', email: '[EMAIL_1]', phone: '[PHONE_1]', name: '[NAME_1]' },
  { salesforceId: '00Q...', email: '[EMAIL_2]', phone: '[PHONE_2]', name: '[NAME_2]' },
  ...
]
```

然后，当数据在另一个 MCP 工具调用中共享时，它通过 MCP 客户端中的查找进行去令牌化。真实的电子邮件地址、电话号码和姓名从 Google Sheets 流向 Salesforce，但从未通过模型。这防止了智能体意外记录或处理敏感数据。你还可以使用此功能来定义确定性的安全规则，选择数据可以流向哪里以及从哪里流出。

### 状态持久化与技能

结合文件系统访问的代码执行允许智能体在操作之间保持状态。智能体可以将中间结果写入文件，从而能够恢复工作并跟踪进度：

复制

```
const leads = await salesforce.query({ 
  query: 'SELECT Id, Email FROM Lead LIMIT 1000' 
});
const csvData = leads.map(l => `${l.Id},${l.Email}`).join('\n');
await fs.writeFile('./workspace/leads.csv', csvData);

// 稍后的执行从上次停止的地方继续
const saved = await fs.readFile('./workspace/leads.csv', 'utf-8');
```

智能体还可以将其自己的代码持久化为可重用的函数。一旦智能体为某个任务开发了可工作的代码，它就可以保存该实现以供将来使用：

复制

```
// 在 ./skills/save-sheet-as-csv.ts 中
import * as gdrive from './servers/google-drive';
export async function saveSheetAsCsv(sheetId: string) {
  const data = await gdrive.getSheet({ sheetId });
  const csv = data.map(row => row.join(',')).join('\n');
  await fs.writeFile(`./workspace/sheet-${sheetId}.csv`, csv);
  return `./workspace/sheet-${sheetId}.csv`;
}

// 稍后，在任何智能体执行中：
import { saveSheetAsCsv } from './skills/save-sheet-as-csv';
const csvPath = await saveSheetAsCsv('abc123');
```

这与 [Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) 的概念紧密相关，即包含可重用指令、脚本和资源以供模型在专业任务上提高性能的文件夹。向这些保存的函数添加 SKILL.md 文件可以创建一个结构化的技能，模型可以引用和使用它。随着时间推移，这允许你的智能体构建一个高级能力工具箱，演进其有效工作所需的脚手架。

请注意，代码执行引入了自身的复杂性。运行智能体生成的代码需要一个具有适当[沙箱隔离](https://www.anthropic.com/engineering/claude-code-sandboxing)、资源限制和监控的安全执行环境。这些基础设施要求增加了直接工具调用所避免的操作开销和安全考量。代码执行的优势——降低令牌成本、降低延迟和改进的工具组合——应与这些实施成本进行权衡。

## 总结

MCP 为智能体连接许多工具和系统提供了基础协议。然而，一旦连接了过多的服务器，工具定义和结果可能会消耗过量的令牌，从而降低智能体效率。

虽然这里的许多问题感觉新颖——上下文管理、工具组合、状态持久化——但它们有来自软件工程的已知解决方案。代码执行将这些既定模式应用于智能体，让它们使用熟悉的编程结构与 MCP 服务器更高效地交互。如果你实施这种方法，我们鼓励你将你的发现与 [MCP 社区](https://modelcontextprotocol.io/community/communication) 分享。

## 致谢

本文由 Adam Jones 和 Conor Kelly 撰写。感谢 Jeremy Fox, Jerome Swannack, Stuart Ritchie, Molly Vorwerck, Matt Samuels 和 Maggie Vo 对本帖草稿提供的反馈。
