# 隆重推出 MedGemma 2：我们最先进的医疗开放模型

        **日期：** 2026-12-03 17:00 UTC
        **链接：** https://blog.google/innovation-and-ai/technology/health/medgemma-2/
        **标签：** Health

        ---

        > *摘要：MedGemma 2 智能健康 AI 的基础*

# 隆重推出 MedGemma 2：我们最先进的医疗开放模型

2026 年 12 月 3 日

|

* [x.com](https://twitter.com/intent/tweet?text=Introducing%20MedGemma%202%3A%20our%20most%20advanced%20open%20model%20for%20healthcare%20%40google&url=https://blog.google/innovation-and-ai/technology/health/medgemma-2/)
* [Facebook](https://www.facebook.com/sharer/sharer.php?caption=Introducing%20MedGemma%202%3A%20our%20most%20advanced%20open%20model%20for%20healthcare&u=https://blog.google/innovation-and-ai/technology/health/medgemma-2/)
* [LinkedIn](https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/technology/health/medgemma-2/&title=Introducing%20MedGemma%202%3A%20our%20most%20advanced%20open%20model%20for%20healthcare)
* [邮件](mailto:?subject=Introducing%20MedGemma%202%3A%20our%20most%20advanced%20open%20model%20for%20healthcare&body=Check out this article on the Keyword:%0A%0AIntroducing%20MedGemma%202%3A%20our%20most%20advanced%20open%20model%20for%20healthcare%0A%0ADevelopers can use MedGemma 2, our most advanced open model for health AI, to build clinical tools for servers or offline devices.%0A%0Ahttps://blog.google/innovation-and-ai/technology/health/medgemma-2/)
* 复制链接

开发人员现在可以使用 MedGemma 2 构建灵活多样的临床工具，临床医生可以使用这些工具查询患者病史并引用医院指南，同时完全离线运行。

---

Gaurav Mohta

Google 研究产品总监

Daniel Golden

Google 研究工程总监

分享

* [x.com](https://twitter.com/intent/tweet?text=Introducing%20MedGemma%202%3A%20our%20most%20advanced%20open%20model%20for%20healthcare%20%40google&url=https://blog.google/innovation-and-ai/technology/health/medgemma-2/)
* [Facebook](https://www.facebook.com/sharer/sharer.php?caption=Introducing%20MedGemma%202%3A%20our%20most%20advanced%20open%20model%20for%20healthcare&u=https://blog.google/innovation-and-ai/technology/health/medgemma-2/)
* [LinkedIn](https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/technology/health/medgemma-2/&title=Introducing%20MedGemma%202%3A%20our%20most%20advanced%20open%20model%20for%20healthcare)
* [邮件](mailto:?subject=Introducing%20MedGemma%202%3A%20our%20most%20advanced%20open%20model%20for%20healthcare&body=Check out this article on the Keyword:%0A%0AIntroducing%20MedGemma%202%3A%20our%20most%20advanced%20open%20model%20for%20healthcare%0A%0ADevelopers can use MedGemma 2, our most advanced open model for health AI, to build clinical tools for servers or offline devices.%0A%0Ahttps://blog.google/innovation-and-ai/technology/health/medgemma-2/)
* 复制链接

---

今天，我们发布了 MedGemma 2，这是我们面向健康 AI 开发人员的最先进的开放模型。MedGemma 2 基于 Gemma 4 构建，并在扩展的临床知识基础上进行了训练，超越了简单的问答功能，能够支持帮助医疗临床人员在现实临床工作流中完成任务的工具。该模型专为临床医生监督而设计，基于 MedGemma 2 构建的应用程序可以帮助临床医生标记缺失的信息、从授权的医疗记录中提取数据、评估临床评分，并依据临床指南回答医疗问题。

构建医疗工具是一项独特的挑战。每个医疗系统都有其自身的临床指南、当地语言、硬件限制以及严格的患者隐私规则。正因如此，我们在 2025 年 [推出了 MedGemma](https://research.google/blog/medgemma-our-most-capable-open-models-for-health-ai-development/)——为全球开发人员提供一个可以适应其服务患者和环境的开放模型。在过去的 18 个月里，开发人员下载 MedGemma 超过 1000 万次，创建了超过 1000 个专门的衍生模型，并构建了各种各样的应用程序。MedGemma 背后的基础研究最近发表在 [《自然·医学》](https://www.nature.com/articles/s41591-026-04626-w)*。*

## 发挥医疗工具宇宙的作用

现代医疗要求临床医生综合来自许多分散系统的数据，以全面了解患者的临床护理。MedGemma 2 包含原生功能，允许使用该模型构建的系统识别何时需要更多信息、调用正确的工具，并帮助临床医生对结果进行推理。

在临床监督和验证的配合下，开发人员可以使用 MedGemma 2 构建以下应用程序：

* **访问患者记录：** 使用 [FHIR](https://en.wikipedia.org/wiki/Fast_Healthcare_Interoperability_Resources)（医疗记录的通用数字语言）查询和分析电子健康记录，以便在适当的时间向临床医生提供正确的患者病史。
* **根据医疗指南计算公式：** 生成开发人员可以在自己的安全环境中运行的代码，以根据既定指南评估临床评分。
* **引用机构指南：** 搜索医学文献（如 PubMed）或医院自己的护理协议，并引用源段落，以便临床医生可以验证回复。

这些功能提供了灵活的基础，同时开发人员保留完全的控制权，以适应和验证其工具以满足其独特的临床环境。

## 调整模型以适应各种环境

由于 MedGemma 2 是开放的，开发人员可以将其改编为应用程序，在其患者数据所在的地方运行，并优化其社区的工作流。

* **MedGemma 2 26B（MoE）：** 推理过程中仅激活 4B 参数，使其在服务器和本地托管方面快速且成本效益高，同时提供先进的推理、摘要、成像和工具使用功能。
* **MedGemma 2 E4B：** 针对手机、平板电脑和笔记本电脑上的设备部署进行了优化。其低内存占用允许移动应用程序在护理点完全离线运行。

## 缩小全球护理差距

医疗机构 [已经在利用 MedGemma](https://blog.google/innovation-and-ai/technology/health/medgemma-global-healthcare/) 构建工具来缩小当地护理差距，从乌干达的农村诊所到肯尼亚的孕产妇健康网络，再到印度的大型公立医院。在坦桑尼亚，Jacaranda Health 对 MedGemma 进行了微调，将其孕产妇健康平台 PROMPTS 带到了当地语言使用者中。该平台使用双向短信，让母亲报告令人担忧的症状，并快速获得护士批准的指导和护理。

在印度，[新德里全印度医学科学研究所（AIIMS）](https://www.youtube.com/watch?v=sZ2n50YV5kI) 正在帮助临床医生管理当地人口的高流量护理。AIIMS 正在改编 MedGemma 和我们其他开放模型，以构建和评估门诊分诊和皮肤科筛查应用程序。

## 开始使用 MedGemma 2

MedGemma 2 现已在 [Hugging Face](https://huggingface.co/collections/google/medgemma-2)、[LiteRT-LM](https://ai.google.dev/edge/litert-lm)、[llama.cpp](https://huggingface.co/collections/ggml-org/medgemma-2)、[Ollama](http://ollama.com/library/medgemma2)、[Unsloth](https://unsloth.ai/docs/models/medgemma-2)、[MLX](https://huggingface.co/collections/nativ-community/medgemma-2) 以及许多第三方生态系统上可用；请参阅我们的 [入门指南](https://developers.google.com/health-ai-developer-foundations/medgemma/get-started) 页面以了解更多信息。Google Cloud 客户可以通过 [Gemini 平台](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2) 部署 MedGemma 2，开发人员可以在 [Hugging Face](https://huggingface.co/litert-community/medgemma-2-e4b-it-litert-lm) 上使用 [LiteRT-LM](https://ai.google.dev/edge/litert-lm) 检查点在设备上尝试 MedGemma 2 E4B。

有关此版本的更多技术细节，请参阅我们在 [Google 研究博客上的配套文章](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers)。

发布在：

## 相关故事

[健康

### 我们分享了构建更安全、更有帮助的健康 AI 的框架。

By
Dr Sarah Montgomery-Taylor](https://blog.google/innovation-and-ai/technology/health/evaluating-health-ai-at-scale/)
[健康

### 为医疗专业人员配备实用的 AI 技能

By
Dr. Michael Howell](https://blog.google/innovation-and-ai/technology/health/google-ai-for-healthcare-professionals-certificate/)
[健康

### 与新加坡合作，将前沿 AI 带到公共卫生

By
Ben King](https://blog.google/innovation-and-ai/technology/health/google-for-health-summit-singapore/)
[健康

### 应用技术理解和治疗疾病

By
Yossi Matias
&
Pushmeet Kohli](https://blog.google/innovation-and-ai/technology/health/ai-health-research/)
[健康

### 《柳叶刀》的一项研究表明，AI 可以改善医患关系。

By
Mike Schaekermann](https://blog.google/innovation-and-ai/technology/health/amie-clinical-study-lancet/)
[健康

### 使用 Google Earth AI 使全球公共卫生更加主动

By
Shravya Shetty
&
Monica Bharel](https://blog.google/innovation-and-ai/technology/health/google-earth-ai/)
