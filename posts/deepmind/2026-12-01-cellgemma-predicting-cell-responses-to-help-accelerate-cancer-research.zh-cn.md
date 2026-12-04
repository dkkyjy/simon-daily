# CellGemma：预测细胞反应以加速癌症研究

        **日期：** 2026-12-01 17:01 UTC
        **链接：** https://deepmind.google/blog/cellgemma-predicting-cell-responses-to-help-accelerate-cancer-research/


        ---


2026年12月1日

|

* [x.com](https://twitter.com/intent/tweet?text=CellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research%20%40google&url=https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)
* [Facebook](https://www.facebook.com/sharer/sharer.php?caption=CellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research&u=https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)
* [LinkedIn](https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/&title=CellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research)
* [邮件](mailto:?subject=CellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research&body=Check out this article on the Keyword:%0A%0ACellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research%0A%0ACellGemma predicts how human cells respond to candidate treatments to help researchers prioritize cancer therapy strategies.%0A%0Ahttps://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)
* 复制链接

我们新发布的开源模型可以预测人类细胞对候选治疗的反应。在与学术合作伙伴的合作中，它帮助研究人员找到了能使先前耐药的肿瘤细胞对CAR-T免疫疗法产生敏感性的药物——这一发现已在实验室中得到验证。

---

Shekoofeh Azizi

Google DeepMind 高级研究科学家和研究负责人

Joelle Barral

Google DeepMind 研究与工程高级总监

分享

* [x.com](https://twitter.com/intent/tweet?text=CellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research%20%40google&url=https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)
* [Facebook](https://www.facebook.com/sharer/sharer.php?caption=CellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research&u=https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)
* [LinkedIn](https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/&title=CellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research)
* [邮件](mailto:?subject=CellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research&body=Check out this article on the Keyword:%0A%0ACellGemma%3A%20Predicting%20cell%20responses%20to%20help%20accelerate%20cancer%20research%0A%0ACellGemma predicts how human cells respond to candidate treatments to help researchers prioritize cancer therapy strategies.%0A%0Ahttps://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)
* 复制链接

---

您的浏览器不支持音频元素。

收听文章

[[duration]] 分钟

此内容由Google AI生成。生成式AI仍处于实验阶段。

语音

速度

语音

速度
0.75X
1X
1.5X
2X

今天，我们推出[CellGemma](https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf)，这是Google DeepMind用于预测细胞对候选治疗反应的下一代开源基础模型。通过模拟人类细胞对药物的反应，CellGemma帮助研究人员虚拟筛选数千种药物和基因靶点，并优先选择最有前景的治疗策略。

在与学术合作伙伴的合作中，我们已经在实验室中测试了CellGemma的预测。这项工作确定了能使先前耐药的肿瘤细胞对人类CAR-T免疫疗法产生敏感性的候选药物。

## 挑战：预测细胞如何适应

药物在细胞内很少只做一件事。击中单个靶点可能会引发许多连接通路中的连锁反应，反应还取决于上下文，例如特定的细胞类型。

由于这种复杂性，通常没有可靠的方法来选择合适的药物或优先选择哪些基因靶点。研究人员经常不得不依靠直觉，直接在实验室测试作用于他们已知基因的药物的效果。这种物理试错过程缓慢且昂贵，这意味着只有极少数可能的治疗策略得到测试。

## 我们的方法：适用于所有实验室环境的单一轻量级模型

CellGemma旨在改变这一局面。基于[Gemma 4 E4B](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/)架构构建，它不需要昂贵的云计算集群来处理繁重的工作负载。相反，CellGemma的小体积意味着全世界的生物学家可以快速、私密且经济地在单个现代工作站GPU上运行大规模虚拟筛选。

在超过5.64亿个细胞状态上进行训练，CellGemma预测细胞对四种主要生物干预类型的反应：

* 化学药物（小分子药物）
* 免疫信号蛋白（细胞因子）
* CRISPR基因扰动
* 真实世界治疗（来自患者肿瘤数据集）

它甚至可以同时模拟遗传变化的组合，以预测它们如何相互作用，帮助研究人员探索多个基因如何协同工作，以及癌症如何找到备用通路来应对治疗。

CellGemma如何在不同上下文和治疗中预测细胞反应。

从细胞基线状态（无论是来自患者肿瘤、免疫细胞还是实验室细胞系）和给定药物、免疫信号或遗传变化开始，CellGemma预测该特定细胞与典型平均反应不同的反应。这隔离了真正的、由治疗驱动的基因活动变化。

## 内部工作原理：CellGemma如何捕捉生物信号

CellGemma的大小仅为去年[27B模型](https://blog.google/innovation-and-ai/products/google-gemma-ai-cancer-therapy-discovery/)的六分之一，却能捕捉到比简单统计平均值多近50%的真实生物信号——这是现有模型难以超越的标杆。为实现这一点，我们在模型处理细胞和治疗的方式上做出了三个关键设计选择：

1. **内置完整基因词汇表：** 标准语言模型将不熟悉的基因名称拆分为更小的片段，称为标记。相反，我们为CellGemma提供了近20,000个专用标记，使每个人类基因都被视为单个完整单元。这保留了每个基因的身份并压缩了数据，使CellGemma能够在其内存中保存更丰富的生物序列，并将任何细胞表示为"细胞句子"——其活跃基因的有序序列。
2. **内置生物上下文：** 为了预测对新药物的反应，CellGemma将每个"细胞句子"与深度生物上下文配对，读取化学药物的分子结构以及基因和细胞因子靶点的局部蛋白质网络。
3. **专注于真正的治疗特异性变化：** 标准模型浪费容量来预测数千个未改变的背景基因或看起来相同的通用细胞应激反应。相反，CellGemma生成一个紧凑的列表，仅包含相对于预期平均反应上升或下降的基因，捕捉特定细胞如何抵抗治疗或激活备用生存通路。这使得CellGemma成为我们研究中唯一一个在衡量模型预测基因活动变化准确性的[32项基准评估](https://gemma.ai/models/cellgemma/model-card/#benchmark-results)中全部超越人群平均水平的模型。

## 从预测到实验室：CellGemma取得的成就

只有在真实细胞中有效的预测才有价值。与学术合作伙伴一起，我们给CellGemma一个肿瘤学挑战，并在实验室中测试其预测：我们能否使抗原低或阴性肿瘤细胞对靶向相同抗原的CAR-T细胞产生敏感性？

CAR-T细胞疗法——一种工程化免疫细胞以识别和攻击显示特定表面靶点（抗原）的癌细胞的免疫疗法——已经改变了血液癌治疗，但在其他恶性肿瘤中面临重大挑战。一个挑战是，如果癌细胞表面没有表达足够的抗原，它们可能不会对疗法产生反应。最近，人们越来越感兴趣通过指导CAR-T细胞对抗名为GPNMB的抗原来靶向多种癌症。我们使用CellGemma运行了超过一百万次虚拟模拟，涵盖近20,000个人类基因的基因组筛选和15,000种药物的化学筛选，以找到增加肿瘤细胞GPNMB表达的方法。

通过结合遗传和化学筛选，CellGemma优先选择了预测能提高GPNMB表达的候选药物。在这些预测的指导下，研究人员在低或检测不到GPNMB的甲状腺癌细胞系中测试了这些药物。几种优先选择的药物成功增加了肿瘤细胞上的GPNMB蛋白表达。值得注意的是，在与人类GPNMB CAR-T细胞共培养之前用这些药物预处理肿瘤细胞可以消灭肿瘤细胞，而单独使用CAR-T细胞则无法做到。这一实验室概念验证展示了CellGemma如何支持疾病建模研究并识别新的治疗通路。

使耐药癌细胞对CAR-T疗法产生敏感性。48小时活细胞荧光显微镜显示甲状腺癌细胞（绿色）与人类GPNMB CAR-T细胞共培养。（左）没有药物预处理，单独使用CAR-T细胞无法清除肿瘤细胞。（右）用CellGemma优先选择的小分子药物预处理肿瘤细胞可提高表面GPNMB水平，使CAR-T细胞能够消灭癌细胞。

## 开始使用CellGemma

通过将CellGemma以开源Apache 2.0许可证发布，我们希望将这些工具直接交到科学界手中。无论您是学术研究人员还是制药公司的计算生物学家，都可以本地运行虚拟筛选以帮助发现解决治疗耐药性的候选组合，在新细胞上下文中探索已知化合物，并优先选择最有希望的靶点用于实验室研究，不仅在肿瘤学领域：

* **阅读完整科学预印本：** "[使用CellGemma预测多样化扰动的转录反应](https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf)"
* **尝试CellGemma：** 可在[Hugging Face](https://huggingface.co/spaces/google/cellgemma)、[Google Colab](https://gemma.ai/models/cellgemma/inference/)和[Google AI Studio](https://aistudio.google.com/apps/bundled/cellgemma-studio)上获取。
* **下载模型：** 在[Hugging Face](https://huggingface.co/google/cellgemma-e4b)上获取CellGemma模型权重。
* **表达合作意向：** 我们正在寻找与少数研究团队合作——您可以通过[此表单](https://forms.gle/6LCpRxyXA31hSYmy5)分享您的提议用例。

发布于：

## 相关故事

[开发者工具

### 智能体如何重塑软件工程

作者：
Lindsay Schneider](https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/)
[Google DeepMind

### 我们发布了人类首次考试和Kaggle黑客松，以测试LLM可靠性。

作者：
Oran Kelly](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/)
[开发者工具

### Genie 4现已在Gemini API上可用。](https://blog.google/innovation-and-ai/technology/developers-tools/genie-4-in-gemini-api/)
[Google DeepMind

### Genie 4现已可用

作者：
Diego Rivas
和
Pavan Kumar](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/)
[Google DeepMind

### 基因组映射如何帮助研究人员更好地理解疾病

作者：
Lindsey Lanquist](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/alphagenome-disease-research/)
[公司公告

### 我们将Adobe的创意和生产工具与您的日常Google应用更紧密地结合。](https://blog.google/company-news/inside-google/company-announcements/adobe-google-partnership-integration/)
