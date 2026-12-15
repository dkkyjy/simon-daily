# Claude Enterprise 支持 Microsoft Purview 敏感度标签（MIP）

**日期：** 2026-12-09 00:00 UTC
**链接：** https://claude.com/resources/articles/microsoft-purview-sensitivity-labels

---

[](https://assets.claude.com/da7f06bf760eb83562cdb7591ea3a69c80b617e0.mp4)

Claude Enterprise 现已支持 Microsoft Purview 敏感度标签（MIP），因此您可以将公司已在文件和电子邮件中使用的分类方式应用于员工使用 Claude 的场景。您可以在 Microsoft 365 连接器和 Claude for Microsoft 365 中屏蔽带标签的内容，通过推理钩子实时检查上传到聊天和项目的文件，并在合规 API 中追溯查看已上传文件的标签。

安全中心也已面向 Claude Enterprise 正式可用，管理员可以通过 Admin API 和合规 API（测试版）查看其组织的连接器。

### 在 Microsoft 365 连接器和 Claude for Microsoft 365 中屏蔽带标签的文件和电子邮件

所有者现在可以选择要屏蔽哪些 Microsoft Purview 敏感度标签。在"组织设置"中连接您的 Microsoft Entra 租户，选择您的标签，Claude 就不会在 Microsoft 365 连接器或 Claude for Excel、PowerPoint、Word 和 Outlook 中对带有这些标签的文件和电子邮件进行处理。一份列表同时涵盖 Microsoft 365 连接器和各个 Office 应用的加载项。

当 Claude 尝试通过 Microsoft 365 连接器打开被屏蔽的文件或电子邮件时，Claude 收到的是通知而非内容。在加载项中，用户会看到 Claude 无法用于该文档或电子邮件的提示。屏蔽某个标签不会改变任何人在 Microsoft 365 中的访问权限。

标签屏蔽取决于 Microsoft 报告的标签，并不涵盖所有文件或所有使用场景，因此请参阅[帮助中心](https://support.claude.com/en/articles/18549037-block-files-and-email-from-claude-by-sensitivity-label)以了解其局限性。

### 使用推理钩子检查上传到聊天和项目的文件

[推理钩子](https://support.claude.com/en/articles/16059458-inference-hooks-overview)可将 Claude 与您组织已使用的数据安全工具连接起来。通过文件检查（现为测试版），当有人在聊天或项目中附加文件时（包括统一 Claude 体验中的聊天），您的工具可以根据文件的 Microsoft Purview 敏感度标签或内容允许或拒绝该文件。被拒绝的文件不会被存储，也不会传递给 Claude。

规则由您在自己的工具中设置。对于现有的推理钩子客户，文件检查默认处于关闭状态，而发送文件内容是一项单独的设置，因此您可以检查标签而无需发送文件本身。文件检查并不涵盖每一个文件或每一个 Claude 使用场景。查看我们的[文档](https://platform.claude.com/docs/en/manage-claude/inference-hooks-file-checks)以了解哪些内容会被检查、哪些不会。

### 在合规 API 中查看已上传文件的标签

您的团队也可以在用户上传文件后查看标签。对于 Word、Excel、PowerPoint 和 PDF 文件，合规 API 活动源中的上传事件现在可以包含从文件中读取的敏感度标签 ID。并非每个标签或每次上传都会被涵盖。这些 ID 会出现在上传事件的一个新字段中，因此您的 SIEM 可以从同一数据源中读取它们，无需新的端点。例如，您可以为"高度机密"标签的 ID 设置告警。

### 在安全中心审查您的安全态势

除敏感度标签之外，安全中心现已面向 Claude Enterprise 客户正式可用。它会将您组织的 Claude Enterprise 设置与 Anthropic 的配置最佳实践进行对比。您可以查看每项控制措施的状态，为 Claude 无法检查的控制措施记录认证声明，并下载 PDF 报告。借助基于角色的访问控制，您现在可以创建自定义角色（例如安全审计员），让相关人员查看安全中心，而无需将其设为所有者。[了解更多信息](https://support.claude.com/en/articles/18246629-review-your-organization-s-security-posture-with-the-security-center)。

### 在 Admin API 和合规 API 中查看您组织的连接器

管理员现在可以使用 Admin API 和合规 API 查看其组织中每个连接器的配置方式、创建者以及最近更新者。此功能以测试版形式面向 Claude Enterprise 提供，但不适用于符合 HIPAA 要求的组织。

### 开始使用

标签屏蔽已面向 Claude Enterprise 正式可用，而[文件检查](https://platform.claude.com/docs/en/manage-claude/inference-hooks-configuration)、[合规 API](https://platform.claude.com/docs/en/manage-claude/compliance-content-data#sensitivity-labels)中的标签 ID 以及[连接器可见性](https://platform.claude.com/docs/en/api/beta/organization/connectors)处于测试版，其可用性因组织而异。
