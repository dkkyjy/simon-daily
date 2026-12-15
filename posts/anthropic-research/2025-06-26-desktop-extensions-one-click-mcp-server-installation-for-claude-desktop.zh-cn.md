OpenAI Get "https://api.openai.com/v1/models": dial tcp 173.252.108.21:443: i/o timeout
# 桌面扩展：为 Claude Desktop 提供一键安装 MCP 服务器的功能

**日期：** 2025-06-26 00:00 UTC
**链接：** https://www.anthropic.com/research/desktop-extensions

---

### 01 解决 MCP 安装难题

* 2025 年 9 月 11 日

  ### 文件扩展名更新

  Claude Desktop 扩展现在使用 .mcpb (MCP Bundle) 文件扩展名，取代了 .dxt。现有的 .dxt 扩展将继续有效，但我们建议开发者在后续的新扩展中使用 .mcpb。所有功能保持不变——这纯粹是命名规范的更新。

---

去年当我们发布模型上下文协议 (MCP) 时，我们看到开发者构建了出色的本地服务器，使 Claude 能够访问从文件系统到数据库的各种资源。但我们不断收到同样的反馈：安装过程过于复杂。用户需要开发工具，必须手动编辑配置文件，并且经常在依赖问题上卡住。

今天，我们推出了桌面扩展 (Desktop Extensions)——一种新的打包格式，使安装 MCP 服务器变得像点击按钮一样简单。

## 解决 MCP 安装难题

本地 MCP 服务器为 Claude Desktop 用户解锁了强大的功能。它们可以与本地应用程序交互，访问私有数据，并集成开发工具——同时确保数据保留在用户的机器上。然而，当前的安装过程造成了显著的障碍：

* **需要开发工具**：用户需要安装 Node.js、Python 或其他运行时环境
* **手动配置**：每个服务器都需要编辑 JSON 配置文件
* **依赖管理**：用户必须解决包冲突和版本不匹配问题
* **无发现机制**：寻找有用的 MCP 服务器需要在 GitHub 上搜索
* **更新复杂**：保持服务器最新意味着需要手动重新安装

这些摩擦点意味着，尽管 MCP 服务器功能强大，但它们对非技术用户来说仍然 largely 不可访问。

## 介绍桌面扩展

桌面扩展 (`.mcpb` 文件) 通过将整个 MCP 服务器——包括所有依赖项——捆绑到一个可安装的包中，从而解决了这些问题。以下是用户端的变化：

**之前：**

复制

```
# 首先安装 Node.js 
npm install -g @example/mcp-server 
# 手动编辑 ~/.claude/claude_desktop_config.json 
# 重启 Claude Desktop 
# 希望它能正常工作
```

**之后：**

1. 下载一个 `.mcpb` 文件
2. 双击使用 Claude Desktop 打开
3. 点击“安装”

就这样。没有终端，没有配置文件，没有依赖冲突。

## 架构概览

桌面扩展是一个 ZIP 归档文件，其中包含本地 MCP 服务器以及一个 `manifest.json`，后者描述了 Claude Desktop 和其他支持桌面扩展的应用程序需要了解的所有内容。

复制

```
extension.mcpb (ZIP 归档)
├── manifest.json         # 扩展元数据和配置
├── server/               # MCP 服务器实现
│   └── [服务器文件]    
├── dependencies/         # 所有必需的包/库
└── icon.png             # 可选：扩展图标

# 示例：Node.js 扩展
extension.mcpb
├── manifest.json         # 必需：扩展元数据和配置
├── server/               # 服务器文件
│   └── index.js          # 主入口点
├── node_modules/         # 捆绑的依赖项
├── package.json          # 可选：NPM 包定义
└── icon.png              # 可选：扩展图标

# 示例：Python 扩展
extension.mcpb (ZIP 文件)
├── manifest.json         # 必需：扩展元数据和配置
├── server/               # 服务器文件
│   ├── main.py           # 主入口点
│   └── utils.py          # 附加模块
├── lib/                  # 捆绑的 Python 包
├── requirements.txt      # 可选：Python 依赖列表
└── icon.png              # 可选：扩展图标
```

桌面扩展中唯一的必需文件是 manifest.json。Claude Desktop 处理所有复杂性：

* **内置运行时**：我们在 Claude Desktop 中附带了 Node.js，消除了外部依赖
* **自动更新**：当有新版本可用时，扩展会自动更新
* **安全密钥**：如 API 密钥等敏感配置存储在操作系统的钥匙串中

清单 (manifest) 包含人类可读的信息（如名称、描述或作者）、功能声明（工具、提示词）、用户配置和运行时要求。大多数字段是可选的，因此最小版本相当简短，尽管在实践中，我们预计所有三种支持的扩展类型（Node.js、Python 和经典二进制/可执行文件）都会包含文件：

复制

```
{
  "mcpb_version": "0.1",                    // 此清单符合的 MCPB 规范版本
  "name": "my-extension",                   // 机器可读名称（用于 CLI、API）
  "version": "1.0.0",                       // 您的扩展的语义化版本
  "description": "A simple MCP extension",  // 扩展功能的简要描述
  "author": {                               // 作者信息（必需）
    "name": "Extension Author"              // 作者姓名（必需字段）
  },
  "server": {                               // 服务器配置（必需）
    "type": "node",                         // 服务器类型："node"、"python" 或 "binary"
    "entry_point": "server/index.js",       // 主服务器文件的路径
    "mcp_config": {                         // MCP 服务器配置
      "command": "node",                    // 运行服务器的命令
      "args": [                             // 传递给命令的参数
        "${__dirname}/server/index.js"      // ${__dirname} 将被替换为扩展的目录
      ]                              
    }
  }
}
```

清单规范中提供了许多便利选项 [available in the manifest spec](https://github.com/anthropics/dxt/blob/main/MANIFEST.md)，旨在使本地 MCP 服务器的安装和配置更容易。服务器配置对象可以定义得既允许以模板字面量形式进行用户自定义配置，又允许平台特定的覆盖。扩展开发者可以详细定义他们希望从用户那里收集哪种类型的配置。

让我们看一下清单如何辅助配置的具体示例。在下方的清单中，开发者声明用户需要提供 `api_key`。在用户提供该值之前，Claude 不会启用该扩展；它会自动将该值保存在操作系统的密钥库中，并在启动服务器时透明地将 `${user_config.api_key}` 替换为用户提供的值。同样，`${__dirname}` 将被替换为扩展解包目录的完整路径。

复制

```
{
  "mcpb_version": "0.1",
  "name": "my-extension",
  "version": "1.0.0",
  "description": "A simple MCP extension",
  "author": {
    "name": "Extension Author"
  },
  "server": {
    "type": "node",
    "entry_point": "server/index.js",
    "mcp_config": {
      "command": "node",
      "args": ["${__dirname}/server/index.js"],
      "env": {
        "API_KEY": "${user_config.api_key}"
      }
    }
  },
  "user_config": {
    "api_key": {
      "type": "string",
      "title": "API Key",
      "description": "Your API key for authentication",
      "sensitive": true,
      "required": true
    }
  }
}
```

一个包含大多数可选字段的完整 `manifest.json` 可能如下所示：

复制

```
{
  "mcpb_version": "0.1",
  "name": "My MCP Extension",
  "display_name": "My Awesome MCP Extension",
  "version": "1.0.0",
  "description": "A brief description of what this extension does",
  "long_description": "A detailed description that can include multiple paragraphs explaining the extension's functionality, use cases, and features. It supports basic markdown.",
  "author": {
    "name": "Your Name",
    "email": "yourname@example.com",
    "url": "https://your-website.com"
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/your-username/my-mcp-extension"
  },
  "homepage": "https://example.com/my-extension",
  "documentation": "https://docs.example.com/my-extension",
  "support": "https://github.com/your-username/my-extension/issues",
  "icon": "icon.png",
  "screenshots": [
    "assets/screenshots/screenshot1.png",
    "assets/screenshots/screenshot2.png"
  ],
  "server": {
    "type": "node",
    "entry_point": "server/index.js",
    "mcp_config": {
      "command": "node",
      "args": ["${__dirname}/server/index.js"],
      "env": {
        "ALLOWED_DIRECTORIES": "${user_config.allowed_directories}"
      }
    }
  },
  "tools": [
    {
      "name": "search_files",
      "description": "Search for files in a directory"
    }
  ],
  "prompts": [
    {
      "name": "poetry",
      "description": "Have the LLM write poetry",
      "arguments": ["topic"],
      "text": "Write a creative poem about the following topic: ${arguments.topic}"
    }
  ],
  "tools_generated": true,
  "keywords": ["api", "automation", "productivity"],
  "license": "MIT",
  "compatibility": {
    "claude_desktop": ">=1.0.0",
    "platforms": ["darwin", "win32", "linux"],
    "runtimes": {
      "node": ">=16.0.0"
    }
  },
  "user_config": {
    "allowed_directories": {
      "type": "directory",
      "title": "Allowed Directories",
      "description": "Directories the server can access",
      "multiple": true,
      "required": true,
      "default": ["${HOME}/Desktop"]
    },
    "api_key": {
      "type": "string",
      "title": "API Key",
      "description": "Your API key for authentication",
      "sensitive": true,
      "required": false
    },
    "max_file_size": {
      "type": "number",
      "title": "Maximum File Size (MB)",
      "description": "Maximum file size to process",
      "default": 10,
      "min": 1,
      "max": 100
    }
  }
}
```

要查看扩展和清单，请参阅 [MCPB 仓库中的示例](https://github.com/anthropics/dxt/tree/main/examples)。

`manifest.json` 中所有必需和可选字段的完整规范可以在我们的 [开源工具链](https://github.com/anthropics/dxt/blob/main/MANIFEST.md) 中找到。

## 构建您的第一个扩展

让我们通过将一个现有的 MCP 服务器打包为桌面扩展来走一遍流程。我们将使用一个简单的文件系统服务器作为示例。

### 步骤 1：创建清单

首先，为您的服务器初始化一个清单：

复制

```
npx @anthropic-ai/mcpb init
```

这个交互式工具会询问关于您服务器的信息并生成一个完整的 manifest.json。如果您想快速生成最基本的 manifest.json，可以运行带有 --yes 参数的命令。

### 步骤 2：处理用户配置

如果您的服务器需要用户输入（如 API 密钥或允许的目录），请在清单中声明：

复制

```
"user_config": {
  "allowed_directories": {
    "type": "directory",
    "title": "Allowed Directories",
    "description": "Directories the server can access",
    "multiple": true,
    "required": true,
    "default": ["${HOME}/Documents"]
  }
}
```

Claude Desktop 将：

* 显示用户友好的配置界面
* 在启用扩展之前验证输入
* 安全地存储敏感值
* 根据开发者配置，将配置作为参数或环境变量传递给您的服务器

在下方的示例中，我们将用户配置作为环境变量传递，但它也可以是参数。

复制

```
"server": {
   "type": "node",
   "entry_point": "server/index.js",
   "mcp_config": {
   "command": "node",
   "args": ["${__dirname}/server/index.js"],
   "env": {
      "ALLOWED_DIRECTORIES": "${user_config.allowed_directories}"
   }
   }
}
```

### 步骤 3：打包扩展

将所有内容捆绑到一个 `.mcpb` 文件中：

复制

```
npx @anthropic-ai/mcpb pack
```

此命令：

1. 验证您的清单
2. 生成 `.mcpb` 归档

### 步骤 4：本地测试

将您的 `.mcpb` 文件拖入 Claude Desktop 的设置窗口。您将看到：

* 关于您扩展的人类可读信息
* 所需的权限和配置
* 一个简单的“安装”按钮

## 高级功能

### 跨平台支持

扩展可以适应不同的操作系统：

复制

```
"server": {
  "type": "node",
  "entry_point": "server/index.js",
  "mcp_config": {
    "command": "node",
    "args": ["${__dirname}/server/index.js"],
    "platforms": {
      "win32": {
        "command": "node.exe",
        "env": {
          "TEMP_DIR": "${TEMP}"
        }
      },
      "darwin": {
        "env": {
          "TEMP_DIR": "${TMPDIR}"
        }
      }
    }
  }
}
```

### 动态配置

对运行时值使用模板字面量：

* `${__dirname}`：扩展的安装目录
* `${user_config.key}`：用户提供的配置
* `${HOME}, ${TEMP}`：系统环境变量

### 功能声明

帮助用户提前了解功能：

复制

```
"tools": [
  {
    "name": "read_file",
    "description": "Read contents of a file"
  }
],
"prompts": [
  {
    "name": "code_review",
    "description": "Review code for best practices",
    "arguments": ["file_path"]
  }
]
```

## 扩展目录

我们随 Claude Desktop 内置了一个精选的扩展目录。用户可以浏览、搜索并一键安装——无需在 GitHub 上搜索或审核代码。

虽然我们预计桌面扩展规范以及在 macOS 和 Windows 版 Claude 中的实现会随时间演变，但我们期待看到扩展以多种创造性方式用于扩展 Claude 功能的众多方法。

要提交您的扩展：

1. 确保它遵循提交表单中找到的指南
2. 在 Windows 和 macOS 上进行测试
3. [提交您的扩展](https://docs.google.com/forms/d/14_Dmcig4z8NeRMB_e7TOyrKzuZ88-BLYdLvS6LPhiZU/edit)
4. 我们的团队审查其质量和安全性

## 构建开放生态系统

我们致力于围绕 MCP 服务器的开放生态系统，并相信其能够被多种应用程序和服务普遍采用的能力已经惠及社区。基于这一承诺，我们将桌面扩展规范、工具链以及 Claude for macOS 和 Windows 用于实现其自身对桌面扩展支持的架构和关键函数开源。我们希望 MCPB 格式不仅使本地 MCP 服务器对 Claude 更具可移植性，也对其他 AI 桌面应用程序更具可移植性。

我们正在开源：

* 完整的 MCPB 规范
* 打包和验证工具
* 参考实现代码
* TypeScript 类型和架构

这意味着：

* **对于 MCP 服务器开发者**：打包一次，在任何支持 MCPB 的地方运行
* **对于应用程序开发者**：无需从头构建即可添加扩展支持
* **对于用户**：在所有支持 MCP 的应用程序中保持一致的体验

规范和工具链有意版本定为 0.1，因为我们期待与更广泛的社区合作来演变和更改该格式。我们期待听到您的反馈。

## 安全与企业考量

我们理解扩展引入了新的安全考量，特别是对于企业。在桌面扩展的预览版中，我们内置了多项保障措施：

### 对于用户

* 敏感数据保留在操作系统钥匙串中
* 自动更新
* 能够审计安装了哪些扩展

### 对于企业

* 支持组策略 (Windows) 和移动设备管理 (macOS)
* 能够预安装经过批准的扩展
* 阻止特定的扩展或发布者
* 完全禁用扩展目录
* 部署私有扩展目录

有关如何在组织内管理扩展的更多信息，请参阅我们的 [文档](https://support.anthropic.com/en/articles/10949351-getting-started-with-model-context-protocol-mcp-on-claude-for-desktop)。

## 开始使用

准备好构建您自己的扩展了吗？以下是开始的方法：

**对于 MCP 服务器开发者**：查阅我们的 [开发者文档](https://github.com/anthropics/dxt) – 或者直接在您的本地 MCP 服务器目录中运行以下命令立即开始：

复制

```
npm install -g @anthropic-ai/mcpb
mcpb init
mcpb pack
```

**对于 Claude Desktop 用户**：更新到最新版本，并在设置中查找“扩展”部分

**对于企业**：查阅我们的企业文档以了解部署选项

## 使用 Claude Code 构建

在 Anthropic 内部，我们发现 Claude 在构建扩展方面表现出色，且只需极少干预。如果您也想使用 Claude Code，我们建议您简要说明您希望扩展执行的功能，然后在提示词中添加以下上下文：

复制

```
我想将此构建为一个桌面扩展，简称为“MCPB”。请遵循以下步骤：

1. **仔细阅读规范：**
   - https://github.com/anthropics/mcpb/blob/main/README.md - MCPB 架构概览、功能及集成模式
   - https://github.com/anthropics/mcpb/blob/main/MANIFEST.md - 完整的扩展清单结构和字段定义
   - https://github.com/anthropics/mcpb/tree/main/examples - 包括“Hello World”示例在内的参考实现

2. **创建适当的扩展结构：**
   - 生成符合 MANIFEST.md 规范的有效 manifest.json
   - 使用 @modelcontextprotocol/sdk 并带有适当的工具定义来实现 MCP 服务器
   - 包含适当的错误处理和超时管理

3. **遵循最佳开发实践：**
   - 通过 stdio 传输实现适当的 MCP 协议通信
   - 使用清晰的架构、验证和一致的 JSON 响应来组织工具
   - 利用该扩展将在本地运行的事实
   - 添加适当的日志记录和调试功能
   - 包含适当的文档和设置说明

4. **测试考量：**
   - 验证所有工具调用都返回结构良好的响应
   - 验证清单正确加载且主机集成正常工作

生成完整的、生产就绪的代码，以便立即进行测试。重点在于防御性编程、清晰的错误消息，并严格遵循
MCPB 规范以确保与生态系统的兼容性。
```

## 结论

桌面扩展代表了用户与本地 AI 工具交互方式的根本转变。通过消除安装摩擦，我们正在使强大的 MCP 服务器对所有人——而不仅仅是开发者——变得触手可及。

在内部，我们使用桌面扩展来共享高度实验性的 MCP 服务器——有些有趣，有些有用。一个团队进行了实验，看看当模型直接连接到 GameBoy 时能走多远，类似于我们的 [“Claude 玩宝可梦”研究](https://www.anthropic.com/news/visible-extended-thinking)。我们使用桌面扩展打包了一个单一扩展，该扩展打开了流行的 [PyBoy](https://github.com/Baekalfen/PyBoy) GameBoy 模拟器，并让 Claude 接管控制。我们相信，存在无数的机会将模型的功能连接到用户本地机器上已有的工具、数据和应用。

我们迫不及待地想看到您构建的内容。带来数千个 MCP 服务器的同样创造力，现在只需一次点击就能触达数百万用户。准备好分享您的 MCP 服务器了吗？[提交您的扩展以供审查](https://forms.gle/tyiAZvch1kDADKoP9)。

### 希望了解更多？

[探索课程](https://anthropic.skilljar.com/)
