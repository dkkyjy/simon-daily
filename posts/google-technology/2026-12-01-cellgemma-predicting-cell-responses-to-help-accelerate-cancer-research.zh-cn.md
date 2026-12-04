# CellGemma：预测细胞反应以加速癌症研究

**日期：** 2026-12-01 17:00 UTC
**链接：** https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/
**标签：** Google DeepMind

---

> *Feed 摘要：CellGemma*

# CellGemma：预测细胞反应以加速癌症研究

2026年12月1日

|

* [x.com](https://twitter.com/intent/tweet?text=CellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research%20%40google&url=https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)
* [Facebook](https://www.facebook.com/sharer/sharer.php?caption=CellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research&u=https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)
* [LinkedIn](https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/&title=CellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research)
* [Mail](mailto:?subject=CellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research&body=Check out this article on the Keyword:%0A%0ACellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research%0A%0ACellGemma predicts how human cells respond to candidate treatments to help researchers prioritize cancer therapy strategies.%0A%0Ahttps://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)
* 复制链接

我们全新的开源模型可预测人类细胞对候选治疗的反应。在与学术合作伙伴的合作中，它帮助研究人员确定了能够使先前对 CAR T 免疫疗法产生抗性的肿瘤细胞重新敏感的候选药物——这一发现已在实验室中得到验证。

---

Shekoofeh Azizi

Google DeepMind 高级研究科学家兼研究负责人

Joelle Barral

Google DeepMind 研究与工程高级总监

分享

* [x.com](https://twitter.com/intent/tweet?text=CellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research%20%40google&url=https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)
* [Facebook](https://www.facebook.com/sharer/sharer.php?caption=CellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research&u=https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)
* [LinkedIn](https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/&title=CellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research)
* [Mail](mailto:?subject=CellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research&body=Check out this article on the Keyword:%0A%0ACellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research%0A%0ACellGemma predicts how human cells respond to candidate treatments to help researchers prioritize cancer therapy strategies.%0A%0Ahttps://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)
* 复制链接

---

您的浏览器不支持音频元素。

收听文章

[[duration]] 分钟

此内容由 Google AI 生成。生成式 AI 为实验性功能

语音

速度

语音

速度
0.75X
1X
1.5X
2X

今天，我们正式推出 [CellGemma，](https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf) 这是 Google DeepMind 用于预测细胞对候选治疗反应的下一代开源基础模型。通过模拟人类细胞对药物的反应，CellGemma 帮助研究人员在虚拟环境中筛选数千种药物和基因靶点，并优先选择最有希望的治疗策略。

在与学术合作伙伴的合作中，我们已经在实验室中测试了 CellGemma 的预测。这项工作确定了能够使先前对 CAR T 免疫疗法产生抗性的肿瘤细胞重新敏感的候选药物。

## 挑战：预测细胞如何适应

一种药物在细胞内很少只做一件事。击中单一靶点可能会在许多相互连接的路径中引发连锁反应，并且反应还取决于上下文，例如特定的细胞类型。

由于这种复杂性，通常没有可靠的方法来选择合适的药物或优先关注的基因靶点。研究人员经常不得不依靠直觉，直接在实验台上测试作用于他们已经很了解的基因的药物。这种物理试错过程缓慢且昂贵，意味着只有极少数可能的治疗策略最终会被测试。

## 我们的方法：适用于所有实验环境的单一轻量级模型

CellGemma 旨在改变这种局面。基于 [Gemma 4 E4B](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/) 架构构建，它不需要昂贵的云计算集群来处理繁重的工作负载。相反，CellGemma 的小体积意味着世界各地的生物科学家可以迅速、私密且经济地在单个现代工作站 GPU 上运行大规模虚拟筛选。

CellGemma 在超过 5.64 亿个细胞状态上进行训练，预测细胞对四种主要类型生物干预的反应：

* 化学药物（小分子药物）
* 免疫信号蛋白（细胞因子）
* CRISPR 基因扰动
* 真实世界治疗（来自患者肿瘤数据集）

它甚至可以同时建模基因变化的组合，以预测它们如何相互作用，帮助研究人员探索多个基因如何协同工作，以及癌症如何找到备份路径来在治疗中存活。

CellGemma 如何跨上下文和治疗预测细胞反应。

从细胞基线状态（无论是患者肿瘤、免疫细胞还是实验细胞系）和给定药物、免疫信号或基因变化开始，CellGemma 预测该特定细胞如何与典型的平均反应不同地做出反应。这隔离了基因活动中真正的、由治疗驱动的变化。

## 幕后：CellGemma 如何捕捉生物信号

CellGemma 的大小仅为我们 [去年 27B 模型](https://blog.google/innovation-and-ai/products/google-gemma-ai-cancer-therapy-discovery/) 的六分之一，但它捕捉到的真实生物信号比简单的统计平均值多近 50%——这是一个现有模型难以超越的基准。为了实现这一点，我们在模型如何处理细胞和治疗方面做出了三个关键设计选择：

1. **内置完整基因词汇表：** 标准语言模型将不熟悉的基因名称拆分为称为 token 的更小片段。相反，我们为 CellGemma 提供了近 20,000 个专用 token，使每个人类基因都被视为单一完整单元。这保留了每个基因的身份并压缩了数据，使 CellGemma 能够在其内存中容纳更丰富的生物序列，并将任何细胞表示为“细胞句子”——其活跃基因的有序序列。
2. **内置生物上下文：** 为了预测对新药物的反应，CellGemma 将每个“细胞句子”与深入生物上下文配对，读取化学药物的分子结构以及基因和细胞因子靶点的局部蛋白网络。
3. **专注于真正的治疗特异性变化：** 标准模型浪费容量来预测数千个未改变的基线基因或看起来相同的通用细胞应激反应。相反，CellGemma 仅生成相对于预期平均反应向上或向下变化的基因紧凑列表，捕捉特定细胞如何抵抗治疗或激活备份生存路径。这使得 CellGemma 成为我们研究中唯一一个在衡量模型预测基因活动变化准确性的 [32 项基准评估](https://gemma.ai/models/cellgemma/model-card/#benchmark-results) 中击败人群平均水平的模型。

## 从预测到实验室：CellGemma 的成就

只有在真实细胞中有效，预测才有价值。与学术合作伙伴合作，我们给 CellGemma 一个肿瘤学挑战，并在实验室中测试其预测：我们能否使抗原低或阴性肿瘤细胞对针对同一抗原的 CAR T 细胞重新敏感？

CAR T 细胞疗法——一种通过工程化免疫细胞以识别和攻击显示特定表面靶点（抗原）的癌细胞的免疫疗法——已经改变了血液癌症治疗，但在其他恶性肿瘤中面临重大挑战。一个挑战是，如果癌细胞表面没有表达足够的抗原，它们可能不会产生反应。最近，通过引导 [CAR T](http://cell.com/cell/fulltext/S0092-8674(26)00651-3?__cf_chl_rt_tk=g_0vVylEsmHupOFSjfmbqb6wuTYvwc3iGfiwLUnB9KQ-1795029875-1.0.1.1-rT88VIpYgO32Lbi8zR.bqWUlAsibGT3m7UofwSJdGYE) 细胞对抗称为 GPNMB 的抗原来靶向多种癌症的兴趣日益增长。我们使用 CellGemma 运行超过一百万次虚拟模拟，涵盖近 20,000 个人类基因的基因组范围筛选和 15,000 种药物的化学筛选，以找到增加肿瘤细胞上 GPNMB 表达的方法。

通过结合基因和化学筛选，CellGemma 优先选择了预测能增强 GPNMB 表达的候选药物。在这些预测的指导下，研究人员在 GPNMB 低或无法检测的甲状腺癌细胞系中测试了这些药物。几种优先选择的药物成功增加了肿瘤细胞上 GPNMB 蛋白的表达。值得注意的是，在与人类 GPNMB CAR T 细胞共培养之前，用这些药物预处理肿瘤细胞清除了肿瘤细胞，而单独的 CAR T 细胞则无法做到。这一实验室概念验证展示了 CellGemma 如何支持疾病建模研究并识别新的治疗路径。

使抗性癌细胞对 CAR T 疗法重新敏感。48 小时活细胞荧光显微镜显示与人类 GPNMB CAR T 细胞共培养的甲状腺癌细胞（绿色）。（左）没有药物预处理，单独的 CAR T 细胞无法清除肿瘤细胞。（右）用 CellGemma 优先选择的小分子药物预处理肿瘤细胞，增强了表面 GPNMB 水平，使 CAR T 细胞能够清除癌细胞。

## 开始使用 CellGemma

通过以开放的 Apache 2.0 许可证发布 CellGemma，我们希望将这些工具直接交到科学界手中。无论您是学术研究人员还是制药公司的计算生物学家，都可以在本地运行虚拟筛选，以帮助发现克服治疗抗性的候选组合，在新细胞上下文中探索已知化合物，并优先选择肿瘤学及其他领域最有希望的靶点用于实验台：

* **阅读完整科学预印本：** "[使用 CellGemma 预测多样扰动的转录反应](https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf)"
* **试用 CellGemma：** 可在 [Hugging Face](https://huggingface.co/spaces/google/cellgemma)、[Google Colab](https://gemma.ai/models/cellgemma/inference/) 和 [Google AI Studio](https://aistudio.google.com/apps/bundled/cellgemma-studio) 上获取。
* **下载模型：** 在 [Hugging Face](https://huggingface.co/google/cellgemma-e4b) 上获取 CellGemma 模型权重。
* **表达合作意向：** 我们正在寻求与精选的研究团队合作——您可以通过 [此表单](https://forms.gle/6LCpRxyXA31hSYmy5) 分享您的提议用例。

发布于：

## 相关故事

[开发者工具

### 智能体如何重塑软件工程

作者
Lindsay Schneider](https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/)
[Google DeepMind

### 我们推出人类首次考试和 Kaggle 黑客松以测试 LLM 可靠性。

作者
Oran Kelly](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/)
[开发者工具

### Genie 4 现已在 Gemini API 上可用。](https://blog.google/innovation-and-ai/technology/developers-tools/genie-4-in-gemini-api/)
[Google DeepMind

### Genie 4 现已可用

作者
Diego Rivas
&
Pavan Kumar](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/)
[Google DeepMind

### 基因组图谱如何帮助研究人员更好地理解疾病

作者
Lindsey Lanquist](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/alphagenome-disease-research/)
[公司公告

### 我们将 Adobe 的创意和生产率工具更紧密地整合到您日常使用的 Google 应用中。](https://blog.google/company-news/inside-google/company-announcements/adobe-google-partnership-integration/)
