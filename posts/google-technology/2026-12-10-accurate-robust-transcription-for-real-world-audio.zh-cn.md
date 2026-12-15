# 面向真实世界音频的精准、稳健转录

**日期：** 2026-12-10 17:00 UTC
**链接：** https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/
**标签：** Gemini models, Developer tools, Google Cloud

---

> *信息流摘要：浅蓝色背景上显示文字"Introducing Gemini Transcribe Live 1 and Gemini Transcribe 1"，旁边有人物图标和 Gemini 星芒标志*

# 面向真实世界音频的精准、稳健转录

2026 年 12 月 10 日

|

* [x.com](https://twitter.com/intent/tweet?text=Accurate%2C%20robust%20transcription%20for%20real-world%20audio%20%40google&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)
* [Facebook](https://www.facebook.com/sharer/sharer.php?caption=Accurate%2C%20robust%20transcription%20for%20real-world%20audio&u=https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)
* [LinkedIn](https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/&title=Accurate%2C%20robust%20transcription%20for%20real-world%20audio)
* [邮件](mailto:?subject=Accurate%2C%20robust%20transcription%20for%20real-world%20audio&body=Check out this article on the Keyword:%0A%0AAccurate%2C%20robust%20transcription%20for%20real-world%20audio%0A%0AGemini Transcribe 1 and Live 1 bring higher-accuracy voice-agent streaming, 8-hour batch transcription, and 1,000-term biasing.%0A%0Ahttps://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)
* 复制链接

Gemini Transcribe Live 1 和 Gemini Transcribe 1 为实时语音智能体、长篇音频以及日常 Google 产品带来更高准确度的语音转文字能力。

---

Parisa Haghani

首席软件工程师

Anton Beckerman

研究产品经理

分享

* [x.com](https://twitter.com/intent/tweet?text=Accurate%2C%20robust%20transcription%20for%20real-world%20audio%20%40google&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)
* [Facebook](https://www.facebook.com/sharer/sharer.php?caption=Accurate%2C%20robust%20transcription%20for%20real-world%20audio&u=https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)
* [LinkedIn](https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/&title=Accurate%2C%20robust%20transcription%20for%20real-world%20audio)
* [邮件](mailto:?subject=Accurate%2C%20robust%20transcription%20for%20real-world%20audio&body=Check out this article on the Keyword:%0A%0AAccurate%2C%20robust%20transcription%20for%20real-world%20audio%0A%0AGemini Transcribe 1 and Live 1 bring higher-accuracy voice-agent streaming, 8-hour batch transcription, and 1,000-term biasing.%0A%0Ahttps://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)
* 复制链接

---

阅读 AI 生成的摘要

我们推出 Gemini Transcribe Live 1 和 Gemini Transcribe 1，这是我们最新的语音转文字模型，专为实时流式传输和长篇批量音频而打造。两款模型在数十种语言中都实现了更高的准确度，能够处理电话通话中的背景噪音，并支持您添加多达 1,000 个自定义词条，以正确捕捉专业词汇。开发者和企业今天即可通过 Google AI Studio 和 Gemini API 开始使用这两款模型进行构建。

摘要由 Google AI 生成。生成式 AI 属于实验性技术。

* 我们推出 Gemini Transcribe Live 1 和 Gemini Transcribe 1，为真实世界音频提供精准的语音转录。
* Gemini Transcribe Live 1 支持 88 种语言的实时流式传输，适用于语音智能体和嘈杂的电话通话。
* Gemini Transcribe 1 可处理长达八小时的预录音频，并提供时间戳和多说话人分离功能。
* 开发者和企业客户今天即可在 Google AI Studio 和 Gemini 中访问这两款全新音频模型。

摘要由 Google AI 生成。生成式 AI 属于实验性技术。

我们推出了两款全新的语音转文字模型——Gemini Transcribe Live 1 和 Gemini Transcribe 1，将语音转化为清晰的文字。它们能够在背景噪音中捕捉实时电话通话，转录长达八小时的录音，并准确拼写药物名称等专业术语。开发者和企业可以利用它们生成精准字幕、区分不同说话人，并构建实用的语音智能体。您将会看到这些更新陆续在 Gemini 应用和 YouTube 上推出。

摘要由 Google AI 生成。生成式 AI 属于实验性技术。

#### 探索其他风格：

* 一般摘要
* 要点
* 基础解释

今天我们宣布推出 Gemini Transcribe Live 1 和 Gemini Transcribe 1，它们是在我们此前发布的[转录模型](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-5-transcribe/)基础上构建的。这是我们首批采用全新命名体系的 [Gemini Audio](https://deepmind.google/models/gemini-audio/) 模型，标志着一个音频模型新纪元的到来，也体现出我们在该领域的研究正在持续加速。两款模型都带来了更高的准确度，并支持您添加多达 1,000 个自定义词条以提升识别效果，分别针对两大核心转录工作流量身定制：

* **Gemini Transcribe Live 1**：专为实时流式级联语音智能体和实时电话通话（8kHz 电话音质）打造，并对简短、嘈杂的口语回复以及字母数字内容具备更强的识别能力。
* **Gemini Transcribe 1**：专为长达 8 小时音频的批量转录打造，提供词级时间戳，并可在 15 分钟以内的录音中识别多达 8 位说话人。

## 在真实世界音频中实现更高精度

转录质量体现在细节之中：一种药物名称拼写正确、一个账号数字按正确顺序被捕捉，或是在背景噪音中听懂一句回复。在各项外部基准测试中，Gemini Transcribe Live 1 和 Gemini Transcribe 1 相比我们[此前的转录模型](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-5-transcribe/)都取得了明显的准确度提升，无论是流式场景还是预录音频场景皆是如此。

在 [Voice Arena](https://voicearena.com/entity-bench) 上，Gemini Transcribe Live 1 在流式场景的词错误率（WER）和实体准确度两项指标上均排名第一，即使在背景嘈杂人声的干扰下仍能保持精准，并在预录音频场景排名第三。相比其前代模型 Gemini 3.5 Transcribe Live 和 Gemini 3.5 Transcribe，两款模型在 Artificial Analysis 上也取得了大幅的准确度提升。在 [Artificial Analysis](https://artificialanalysis.ai/speech-to-text/streaming) 上，Gemini Transcribe Live 1 的流式 WER 达到 2.6%（总排名第三），而 Gemini Transcribe 1 的非流式 WER 为 2.2%，优于此前的 2.6%。

Gemini Transcribe Live 1 在日常背景噪音环境下同样表现出色。在覆盖 12 个地区的 Simple Voice Queries（[SVQ](https://huggingface.co/datasets/google/mseb_svq)）流式基准测试中，它在所有竞品中位居榜首，并在真实世界音频条件下超越了我们此前的转录模型 Gemini 3.5 Transcribe Live，准确度接近其在干净语音下的水平。

## 跨语言和口音的一致准确度

Gemini Transcribe Live 1 支持 88 种语言，Gemini Transcribe 1 支持 93 种语言。在 Voice Arena 上，Gemini Transcribe Live 1 在全部七种受评估口音的 WER 和实体准确度方面均取得最佳表现。在 FLEURS 上，两款模型在 25 种主要语言中均保持了持续较低的词错误率，其中 19 种的 WER/CER 低于 5%。

它们还能自动识别并返回所 spoken 音频的语言标签，使下游应用无需手动选择语言，即可自动路由通话、选用地区格式，并触发地区合规工作流。

## 嘈杂电话线路上的实时语音智能体

联络中心和实时支持中心是实时语音转文字接受考验的地方：经过压缩的 8kHz 电话音频、背景嘈杂人声，以及只用一句简短的"是"或几个字作答的来电者。Gemini Transcribe Live 1 能够在嘈杂电话线路上的语音智能体快速轮替对话中保持稳定，不会过早打断说话人。它还能准确捕捉用户口述的字母数字账号代码。

观看 Gemini Transcribe Live 1 如何应对嘈杂的 8kHz 电话音频、背景嘈杂人声以及语音智能体的快速轮替对话。

## 长达 8 小时的转录，并附带词级时间戳

会议、财报电话会议和播客往往长达数小时。Gemini Transcribe 1 能够处理长达 8 小时的连续音频而不遗漏录音内容，处理预录音频的速度比 Gemini 3.5 Transcribe 快约 30%。词级时间戳让团队可以直接构建同步字幕、字幕对齐和合规审查工具。

在一次请求中转录一段 6 小时 37 分钟的录音，并附带词级时间戳和精准的实体识别。Gemini Transcribe 1 支持长达 8 小时的录音。

## 最多 1,000 个词条的自定义词汇上下文偏置

在金融、法律和客服支持等领域，一个拼错的词条就可能改变一份记录的含义，无论它是药物名称、股票代码还是法律引注。借助自定义词汇偏置功能，团队可以在单次请求中传入多达 1,000 个特定领域的词条，这样 Gemini Transcribe Live 1 和 Gemini Transcribe 1 就能在说到这些词时正确拼写，而在未说及时将其排除。

在 Gemini Transcribe 1 中，使用自定义医学词汇表（最多支持 1,000 个词条）准确拼写复杂的药物名称。

## 升级的多说话人识别，最多支持 8 位说话人

准确区分不同说话人对视频转录至关重要。对于 15 分钟以内的录音，Gemini Transcribe 1 可以在单次请求中清晰区分多达 8 位说话人。

清晰地区分多达 8 位说话人的发言轮次，并附带词级时间戳。

## 来自合作伙伴、开发者和企业的早期成果

无论您是要构建全新的级联语音智能体，还是要扩展大容量的联络中心和媒体转录流水线，Gemini Transcribe 1 和 Gemini Transcribe Live 1 都能直接融入现有的生产架构，可通过 [Google AI Studio](https://aistudio.google.com/) 和 [Gemini for business](https://cloud.google.com/ai) 使用。Pipecat、Agora、LiveKit 和 Stream 等实时语音平台已在集成 Gemini Transcribe Live 1，团队可以直接将流式转录接入语音智能体、电话流水线和 Web 应用：

早期接入的团队已经在多语言语言治疗、有声书质量控制、联络中心以及实时语音智能体字幕等场景中投入使用了 Gemini Transcribe 1 和 Gemini Transcribe Live 1：

### 开始使用我们最新的转录模型

Gemini Transcribe Live 1 和 Gemini Transcribe 1 从今天起陆续推出：

* **面向开发者：** 即日起可通过 [Gemini API](https://ai.google.dev/gemini-api/docs/audio) 和 [Google AI Studio](https://aistudio.google.com/) 使用。
* **面向企业：** 已在 [Gemini for business](https://cloud.google.com/ai) 中全面开放，可通过 [API](https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1) 和[控制台](https://console.cloud.google.com/agent-platform/studio/multimodal-live?model=gemini-transcribe-live-1)使用。
* **面向消费者：** 即日起可在 [Gemini 应用](https://gemini.google/about/)和 [YouTube](https://www.youtube.com/) 上使用，为所有视频（包括 Shorts）提供自动字幕，并将陆续登陆 [Chrome](https://www.google.com/chrome/) 和 [Google Antigravity](https://antigravity.google/)。

## 在收件箱中获取 Google 的最新资讯

订阅我们的新闻通讯，获取产品更新、活动信息、特别优惠等更多内容。

完成。只差最后一步。

请查看您的收件箱以确认订阅。

您也可以使用其他电子邮件地址进行订阅。

您的信息将按照 [Google 隐私政策](https://policies.google.com/privacy)使用。您可以随时选择退出。

发布于：

## 相关报道

[开发者工具

### 在符合条件的编码智能体中试用您的 Google AI Ultra 方案

作者
Seth Odoom
与
Evan Otero](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/)
[来自我们 CEO 的信息

### 将 Gemini 智能体带给各地的企业

作者
Sundar Pichai](https://blog.google/company-news/inside-google/message-ceo/gemini-agent-expansion/)
[Gemini 模型

### Nano Banana 3 为您的图像带来精准的创作控制

作者
Bea Alessio
与
Nicole Segaran](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/)
[Google Labs

### 将 Nano Banana 3 引入 Google Flow

作者
News from Google 团队](https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-nano-banana-3/)
[开发者工具

### 加入 Google 与 Kaggle 全新推出的 AI 评估强化课程

作者
Anant Nawalgaria
与
Frank Guan](https://blog.google/innovation-and-ai/technology/developers-tools/kaggle-ai-evaluation-intensive-course-january-2027/)
[开发者工具

### 推出 Gemini API 中的对话中途指令功能

作者
Trey Nguyen
与
Daniel Kyme](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/)
