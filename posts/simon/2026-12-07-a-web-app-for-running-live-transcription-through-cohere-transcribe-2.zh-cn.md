# 一个通过 Cohere Transcribe 2 运行实时转录的 Web 应用

**日期：** 2026-12-07 21:46 UTC
**链接：** https://simonwillison.net/2026/Dec/7/transcribe-2/
**标签：** projects, youtube, ai, generative-ai, llms, cohere, vibe-coding, claude-code, speech-to-text

---

> *摘要：Cohere 今天早上发布了他们全新的 Transcribe 2 系列语音转文字模型——共两个模型，一个全尺寸版本和一个"nano"变体，均采用 Apache 2.0 许可证。我让 Claude Opus 5.5 帮我构*

# [Simon Willison 的网络日志](/)

[新闻通讯](/newsletters/)

**赞助商：** Oracle——通过 MCP 为你的 AI 打造一个每个工具都能共享的第二大脑。[立即构建](https://fandf.co/4jjPySW)

## 一个通过 Cohere Transcribe 2 运行实时转录的 Web 应用

2026 年 12 月 7 日

Cohere 今天早上[发布了他们全新的 Transcribe 2 系列](https://cohere.com/blog/transcribe-2)语音转文字模型——共两个模型，一个全尺寸版本和一个"nano"变体，均采用 Apache 2.0 许可证。我让 Claude Opus 5.5 帮忙构建了一个 Web 应用来测试这些模型，并将其升级为支持实时转录。

新模型在 [Hugging Face OpenASR 排行榜](https://huggingface.co/spaces/hf-audio/open_asr_leaderboard)上表现优异。[完整模型](https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/main)大小为 4.32GB，而 [Nano 模型](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/main)仅为 933MB。Cohere 在[这里提供了一个实时演示](https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0)。

今天早上我在手机上读到了这些新模型的消息，由于我配置了 [Claude Code Remote Control](https://code.claude.com/docs/en/remote-control)，我在我的 MacBook Pro 上启动了一个远程会话，让 Claude 安装模型并弄清楚如何运行它。

经过几次迭代——几乎全部通过手机完成，并使用 [Tailscale](https://tailscale.com) 预览应用——我做出了一个效果非常好的东西。

代码位于 [simonw/cohere-transcribe-ui](https://github.com/simonw/cohere-transcribe-ui)。该应用允许你上传音频，或通过麦克风录音，使用两个模型中的任意一个（或同时使用两个）来转录音频。

最好的功能是**实时转录**模式，它能在你说话时直接显示结果。

实时转录并未得到模型的直接支持，但 Claude Opus 5.5 想出了一个办法：我们可以检测音频中的短暂停顿，然后处理从起始点到该停顿之间的所有内容，随后随着音频片段不断变长而持续重新处理，直到达到 20 秒的上限。

这是[一个视频演示](https://www.youtube.com/watch?v=Zru_YHvgCFM)，展示了该功能的实际效果。UI 偶尔需要替换一个词——例如"ocean"变成了"oceonography"——当更长的音频片段揭示出最初的猜测不正确时。

发布于 [2026 年 12 月 7 日](/2026/Dec/7/) 晚上 9:46 · 在 [Mastodon](https://fedi.simonwillison.net/@simon)、[Bluesky](https://bsky.app/profile/simonwillison.net)、[Twitter](https://twitter.com/simonw) 上关注我，或[订阅我的新闻通讯](https://simonwillison.net/about/#subscribe)

## 更多近期文章

* [Lenny's Podcast：编程已被解决——接下来我们做什么？](/2026/Nov/29/lennys-podcast/) - 2026 年 11 月 29 日
* [代码驱动的 AI 插图比专用图像模型生成的图像更有用](/2026/Nov/28/code-driven-ai-illustrations/) - 2026 年 11 月 28 日
* [十二个月内的三个 LLM 拐点](/2026/Nov/24/llm-inflection-points/) - 2026 年 11 月 24 日
* [Ladybird 的首个 alpha 版本发布](/2026/Nov/23/ladybird/) - 2026 年 11 月 23 日

这是 Simon Willison 撰写的**一个通过 Cohere Transcribe 2 运行实时转录的 Web 应用**，发布于 [2026 年 12 月 7 日](/2026/Dec/7/)。

[projects
569](/tags/projects/)
[youtube
73](/tags/youtube/)
[ai
2,351](/tags/ai/)
[generative-ai
2,086](/tags/generative-ai/)
[llms
2,050](/tags/llms/)
[cohere
7](/tags/cohere/)
[vibe-coding
105](/tags/vibe-coding/)
[claude-code
138](/tags/claude-code/)
[speech-to-text
23](/tags/speech-to-text/)

**上一篇：** [Lenny's Podcast：编程已被解决——接下来我们做什么？](/2026/Nov/29/lennys-podcast/)

### 每月简报

赞助我 **$10/月**，即可获得每月最重要 LLM 发展的精选邮件摘要。

付费让我少给你发点！

[赞助并订阅](https://github.com/sponsors/simonw/)

* [披露声明](/about/#disclosures)
* [版本说明](/about/#about-site)
* ©
* [2002](/2002/)
* [2003](/2003/)
* [2004](/2004/)
* [2005](/2005/)
* [2006](/2006/)
* [2007](/2007/)
* [2008](/2008/)
* [2009](/2009/)
* [2010](/2010/)
* [2011](/2011/)
* [2012](/2012/)
* [2013](/2013/)
* [2014](/2014/)
* [2015](/2015/)
* [2016](/2016/)
* [2017](/2017/)
* [2018](/2018/)
* [2019](/2019/)
* [2020](/2020/)
* [2021](/2021/)
* [2022](/2022/)
* [2023](/2023/)
* [2024](/2024/)
* [2025](/2025/)
* [2026](/2026/)
