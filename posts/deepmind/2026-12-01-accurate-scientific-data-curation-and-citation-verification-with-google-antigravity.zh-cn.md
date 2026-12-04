# 借助 Google Antigravity 实现精准的科研数据整理与引用验证

        **日期：** 2026-12-01 16:58 UTC
        **链接：** https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/


        ---

        > *摘要：新的“科学文献”定制功能可将论文转化为数据集并验证手稿。*

[跳转到主要内容](#page-content)



2026年12月1日 科学

# 借助 Google Antigravity 实现精准的科研数据整理与引用验证

Anoushka Mazumdar, Lindsay Willmore, Taylan Cemgil, Johannes Welbl

[在 Google Antigravity 上探索科学](https://antigravity.google/use-cases/science)

分享

为了帮助研究人员减少浏览文档的时间，从而将更多精力投入到推动科学发现上，我们在 [Antigravity](https://antigravity.google/use-cases/science)（我们的代理式科学工作台）中推出了新的**科学文献**定制功能。

科学文献是人类知识和发现的累积记录。在设计湿实验、训练新的机器学习模型或验证临床假设之前，研究人员都会查阅文献，将新想法与现有的同行评审证据进行比对。

然而，随着每年出版数百万篇论文，处理文献已成为一项耗时的工作，可能成为科学发现过程中的主要瓶颈。关键数据可能隐藏在文本、图表和补充电子表格中。逐一核实每个参考文献和主张与原始资料的一致性十分繁琐。即使在大规模操作下，检索完整论文以提取数据和验证主张也可能缓慢且不稳定。

我们的两个新的文献定制功能现已作为科学文献插件的一部分提供，该插件是一系列用于与论文和预印本交互的技能与可视化工具。这些新的定制功能围绕严格的溯源和可追溯性构建，旨在通过增强人机协作来支持科学家：

* **数据集整理员：** 从 PDF、图表和补充材料中提取并整合定量与定性数据。它将数周的手工电子表格整理工作压缩为数小时，同时将提取的数据点直接链接到论文中的来源，便于溯源追踪。
* **引用检查员：** 通过将参考文献与权威数据库进行比对，并检查被引用文献的文本是否在逻辑上支持文中的每一项主张，从而对科学论文进行审计。它帮助作者、审稿人和读者捕捉可能存在的虚构参考文献和无依据的归因。

为了在 Antigravity 上支持这两种以及其他基于文献的工作流，我们还改进了代理式检索能力，通过 Paper Finder 技能在开放存储库中检索开放获取的 PDF、XML、图表和补充材料。这种程序化检索级联一致且高效地获取科学家所需的上下文，同时尊重速率限制。

## 数据集整理员：将非结构化论文转化为可验证的数据集

#### 有价值的数据被困在文本、图表和补充材料中

训练和评估机器学习模型、进行荟萃分析以及更新生物数据库都需要来自数百项研究的结构化数据。然而，关键测量值（从病毒中和滴度到作物营养谱）散落在文本、图表、PDF 表格和多标签 Excel 补充材料中，通常使用不一致的单位和技术术语。手工整理需要数百个专家小时，而现成的 LLM 和临时脚本会在开放式提示下做出无声的模式假设，仅在阅读摘要后停止，无法获取补充文件（如 .xlsx 或 .cif 归档）或次级工作表标签，并且在 PDF 表格跨页时会丢弃行。

借助 Antigravity 中的最新模型和定制功能，使用 Gemini 进行数据集整理比以往任何时候都更准确、更具可扩展性和更值得信赖。

#### 工作流：带有溯源验证的并行提取

为了说明这在实践中如何运作，想象研究人员正在使用已发表的实地研究分析森林种植园中的碳封存模式。

**（代理执行的操作）：** 首先，科学家和代理共同设计并完善目标 JSON 模式，就应捕获的确切测量值、单位、实验条件和本体映射达成一致。编排器获取全文和补充材料，无论是网上开放获取还是用户上传。然后，并行子代理被分派到论文批次中。每个子代理提取标准化值及其确切的逐字字符串、页码和表格/图表或电子表格单元格坐标，用于溯源验证。

#### 在整理数据集查看器中进行自动验证

整理数据集查看器将这种协作带入一个交互式工作区：科学家可以检查随着数据流式传输而整理的数据集，跟踪整理的实时阶段，并查看关于所用论文的更多详细信息——然后可以通过聊天进行完善或导出为 CSV 或 Excel（.xlsx）。

溯源验证是代理与科学家协作验证提取数据质量的核心。内置验证确定性地检查每个整理项目是否与其分配的来源文本或图表匹配。查看器帮助用户通过点击任何单元格直接跳转到源论文中数据周围的高亮边界框，从而验证提取数据的质量，实现对数据周围上下文的精确确认和理解。

在整理数据集查看器中点击任何提取的单元格，将打开源论文中数据周围带有边界框的确切页面。

#### 性能指标

为了严格评估代理系统在无需 LLM 自动评分器的情况下重现专家整理数据集的能力，我们在来自自然科学、物理科学和社会科学的 **12 个手工整理基准（1,036 篇论文）**上对模型和代理框架进行了基准测试。每个基准对定量和分类真值字段（如酶动力学常数、晶体尺寸、系外行星质量和经济弹性）进行精确度、召回率和 F1 分数的程序化评分。

跨 12 个专家整理的科学基准（1,036 篇论文）的多论文批量整理准确率（平均 F1），涵盖自然科学、物理科学和社会科学（详见[白皮书](https://www.google.com/url?q=https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf&sa=D&source=docs&ust=1796048670018896&usg=AOvVaw1ZGZQmmoK8ej3XDS5AVoYr)）。

在 Google Antigravity 上运行的 Gemini 4 Carbon 实现了较高的总体准确率（0.65 F1），平均成本约为每篇论文 1.05 美元，而 Neon 以极低的成本实现了几乎相同的性能（0.63 F1，约每篇论文 0.38 美元）。API 成本反映了截至 2026 年 12 月 1 日的标准公开列表价格（包括提示缓存和思考令牌，不包括 Google Antigravity、Claude Code 或 OpenAI Codex 的框架定价——详见[白皮书](https://www.google.com/url?q=https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf&sa=D&source=docs&ust=1796048670018896&usg=AOvVaw1ZGZQmmoK8ej3XDS5AVoYr)）。

我们发现，随着最新的 **Gemini 4 模型**的发布，多论文整理准确率有了巨大提升。**Carbon 实现了最高准确率（0.65 F1，约每篇论文 1.05 美元），而 Neon 提供了出色且经济的性能（0.63 F1，约每篇论文 0.38 美元）**。这两个模型都能更全面地解析全文和补充材料，同时过滤非目标记录，并解决早期模型经常遗漏 .cif 或 .xlsx 文件的问题。

在定性方面，我们也在实际科学工作流中看到了强劲的结果。

幻灯片 1/5

> “2021年，我们发布了 RefPlantNLR，这是一个包含481个经实验验证的植物免疫受体的数据库，手工编译耗时一年。使用数据集整理员，我在不到一周的时间内添加了410个受体，利用旅行和会议间隙完成工作：254个来自五年间的新论文，156个来自专利申请。这是85%的扩展，使总数达到891个，并将覆盖范围扩展到之前未代表的植物目。这为我们理解和工程化植物免疫提供了更丰富的资源。”

Sophien Kamoun

教授，赛恩斯伯里实验室

> “我们一直在使用数据集整理员来扩展我们现有的 FoodSeq 参考数据库（3,688条记录/3,618个物种），添加同行评审文献和机构来源中记录的供人类食用的食物。很快它就能毫无问题地扫描一千篇论文——从354个来源中提取了18,574条记录，并新增了7,663个物种，使我们的综合数据库达到11,281个独特生物物种的22,262条验证记录。我非常喜欢整理数据集查看器工具！它使得验证数据库中的条目和检查每个条目的来源变得极其容易。”

Sarah Brown

博士，杜克大学可食用地图项目博士后研究员

> “我只需要描述我想要的内容，比如论文、图表和字段，就能得到一个结构化数据集。对于巴姆巴拉豆这样的作物，其数据散落在论文和旧项目报告中，这正是我们需要的帮助。”

Sean Mayes

教授，诺丁汉大学

> “我们目前正在构建 SharkipediaBenchmark，这是一个自动化的双读者科学文献提取基准，评估前沿模型从约250篇同行评审PDF中提取结构化鲨鱼和鳐鱼生活史参数（年龄、生长、成熟和繁殖）的能力。在我们对26篇开发论文的试点评估中（最终目标是可靠地运行提取流程后摄入全部10,000篇论文语料库），Gemini 4 Argon 在主特征记录上实现了0.944的召回率。”

Nick Dulvy

教授，西蒙弗雷泽大学

> “整理稳健且开放的传染病数据集是理解生物过程的基础，并为设计治疗干预措施提供了可能性。Antigravity 无疑为此工作注入了强劲动力。”

Bernardo Gutierrez

博士后研究员，牛津大学

在我们的[白皮书](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf)中阅读我们全面的方法论、基准套件和比较基因组学案例研究。

## 引用检查员：自动化的参考文献和主张验证

#### 捕捉引用错误和无依据的主张

科学可信度依赖于准确的引用。然而，随着出版量的增长和生成式 AI 进入写作工作流，作者、同行评审者和读者面临两种日益增加的风险：参考文献幻觉（不存在或不匹配的参考文献）和无依据的主张归因（引用了一篇真实但并未逻辑支持所述主张的论文）。手动交叉检查数十个参考文献并在被引用的 PDF 中搜索支持性段落可能需要数小时。

借助 Antigravity 中的引用检查员技能，我们可以可靠地将这些小时的审查压缩为几分钟。

#### 工作流：针对存在性和蕴含性的双层审计

假设一位作者或审稿人希望在提交或出版阶段审计一份包含 60 个参考文献和超过 100 个文中主张的论文手稿。

代理使用底层的引用检查员技能提取每个参考文献和文中主张，并运行双层审计：

1. **参考文献存在性检查：** 将每个参考文献与 CrossRef、OpenAlex 和标准网络搜索中最接近的匹配结果进行比较，以标记可能需要修复的潜在不一致之处。
2. **主张蕴含性检查：** 获取匹配参考文献的可用开放获取全文，并测试被引用的论文是否支持归因于它的主张。

#### 在引用检查查看器中进行交互式审计

引用检查查看器允许用户在一个交互式查看器中可视化参考文献存在性和主张归因检查的结果，构建在他们原始 PDF 的上下文之上。

![您的浏览器不支持视频标签。](/static/images/fallback/video_poster_fallback_light.57b61d57842a.jpg)[![您的浏览器不支持视频标签。](/static/images/fallback/video_poster_fallback_light.57b61d57842a.jpg)](https://storage.googleapis.com/gdm-deepmind-com-prod-public/media/FRa_vkmnYG_Xo-Bv/blog__antigravity_science__figure__04.mp4#t=0.1)

引用检查查看器在手稿 PDF 上高亮显示主张和参考文献，并展示支持分类的逐字证据。

**参考文献存在性**：此检查的目标是提醒用户存在问题的参考文献（*主要不一致*）或在期刊、版本等属性上存在细微差异的参考文献（*次要不一致*）。用户可以按类别过滤参考文献并调查发现的任何不一致之处。如果用户在原始论文中观察到真实的不一致之处，他们可以直接使用格式正确的参考文献。

**主张蕴含性**：引用检查查看器显示与其参考文献相关的主张，以及被引用参考文献全文中支持该主张的上下文。系统邀请用户进一步审查代理无法找到确凿支持证据的“不确定”主张。如果参考文献全文作为开放获取在线可用或由用户直接上传，则可以检索。

**人机协作**是有效使用审计的关键。验证细微的主张是否真正得到被引用参考文献的支持通常是一项模糊的任务，需要领域判断。已发表的作品通常有许多不同版本，每个版本都有细微差异。我们的目标不是取代人类判断，而是帮助研究人员与代理协作，自行进行这些检查。

#### 性能指标

为了评估参考文献存在性检查，我们抽样了 17 篇论文（8 篇被 [GPTZero](https://gptzero.me/news/iclr-2026) 标记为有问题，9 篇已发表的 ICLR 2026 对照论文），共包含 969 个参考文献（74 个有问题 + 895 个有效）。使用 Gemini 4 Argon，我们的引用检查员实现了 **90.2%（± 0.7%）的精确度**和 **70.1%（± 1.8%）的召回率**。

主张蕴含性检查分为两个基本操作：

* 归因主张识别：将逐字主张提炼为带有上下文的、可验证的归因主张。Gemini 4 Carbon 在此任务上的性能为 74.1% 的精确度和 90.8% 的召回率，在引用论文中的接地率为 89.1%。
* 归因主张验证：确定每个陈述的归因主张是否与匹配的源材料相关或在逻辑上得到支持。Gemini 4 Carbon 在此任务上的性能为 95.1% 的精确度和 76.2% 的召回率，准确率达到 86.0%，在评分者间一致性方面达到饱和。

我们已经看到研究人员在我们的引用检查员技能中发现了价值。

幻灯片 1/4

> “作为作者、论文评审人和课程讲师，我对引用检查员进行了测试——它捕捉到了无依据的主张和手工检查容易忽略的细微参考文献错误。在我自己的手稿草稿中，检查全文 PDF 精准定位了14个参考文献中2个主张薄弱的参考文献。审计我手动评分的49个参考文献的硕士论文时，标记了一份未发表的投稿和4个我评估时遗漏的不一致之处。它甚至轻松扩展到验证33个学生项目的引用。”

Cumhur Erkut

技术科学博士，奥尔堡大学哥本哈根分校副教授

> “Antigravity 的引用检查员在协助验证参考文献方面相比不透明的终端代理是一个重大进步。它使我能够系统地捕捉不一致之处和习惯性共引，其中只有被引用的论文之一支持主张。我特别喜欢引用查看器，它让我可以在被引用源的相关段落旁边直接在 PDF 中检查主张。”

Melih Barsbey

博士后研究员，伦敦帝国理工学院

> “这是一个非常实用的工具，帮助我更清晰地描述我的工作，区分我的贡献与之前的工作，并识别模糊之处或无意的疏忽，比如忽略相关文献。总体而言，它帮助我提高了工作的清晰度和质量，我肯定会继续使用它。”

Çağatay Yıldız

博士后研究员，蒂宾根大学

> “我在东非小细胞肺癌方面的博士工作涉及评估 WHO ICTRP 和 ClinicalTrials.gov 上的39项临床试验，以支持前瞻性的小细胞肺癌 in silico 新抗原发现。引用检查员帮助我在几分钟内分析和准确验证了我论文中的69个参考文献和129个科学主张，否则手动操作需要数天。毫无疑问，这将使我能够将更多时间投入到实际科学工作中，从而产生更高质量的结果。”

Eva Akurut

博士生，非洲生物信息学与数据密集型科学卓越中心，马凯雷雷大学

我们随附的[白皮书](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf)中描述了各个组件的更多细节和评估。

## 高效、负责任的文献检索

跨各种标识符（DOI、PMID、PMCID、arXiv ID、标题）检索开放获取全文、图表和补充材料需要负责任的速率限制，以尊重网络基础设施并防止无指导的 AI 浏览造成的令牌浪费。

新的 Paper Finder 技能采用基于脚本的流水线，仅在必要时调用代理，从而最小化令牌使用量。在初始设置时，Paper Finder 配置可选的礼貌池凭据（如 OpenAlex API 密钥或 Unpaywall/NCBI 电子邮件）以管理速率限制和身份识别。如果请求的出版物仅存在于付费墙或登录屏幕之后，代理将被指示通知用户，而不尝试访问该内容。它可供 Antigravity 中的一般代理使用，并集成到数据集整理和引用检查工作流中。

## 推进值得信赖的、以文献为基础的科学

**数据集整理员**和**引用检查员**将严谨的文献工作流带到 [Google Antigravity](https://antigravity.google/use-cases/science)——将自动化提取、审计和检索与交互式查看器相结合，使科学家与原始证据保持连接。

这次发布仅仅是个开始：我们继续致力于扩展基于文献的工作流，扩大对开放科学语料库的负责任访问，并深化科学家与代理之间的交互式协作。

数据集整理员、引用检查员和 Paper Finder 技能现已在 Google Antigravity 上提供。下载 Antigravity App 并从定制市场中的科学书架安装科学文献插件，开始使用这些技能。

企业用户也可以选择“使用商业账户”并使用 Google Cloud 凭据登录 Antigravity App，开始使用数据集整理员和引用检查员。

如果您想探索 Antigravity 中的其他文献相关工作流，请查看**团队协作**中的**文档审查**，首次发布于[团队协作：当 AI 成为研究伙伴](https://antigravity.google/blog/teamwork-when-ai-becomes-a-research-partner)。基于 Antigravity 的多代理编排框架，文档审查将上传的 PDF 或 LaTeX 手稿分解为逻辑部分，分派并行代理从多个角度批判每个部分，并在合成优先审查报告之前直接对照源页面抽查报告的问题。文档审查是 Google 更广泛的用于技术文档验证的代理式 AI 系统 [Google Deep Review](https://research.google/blog/analyzing-technical-documents-with-deep-review/) 在 Antigravity 上的实现，该系统已对旗舰计算机科学和机器学习会议上的超过 16,000 篇手稿提供了反馈。

[在 Google Antigravity 上探索科学](https://antigravity.google/use-cases/science)

## 致谢

我们感谢数据集整理员、引用检查员、影响力加速器以及科学版 Google Antigravity 的团队和贡献者：Kathryn Tunyasuvunakool, Karl Kremling, Silu Tang, Elias Hariz, Elisa Wong, Mouad Naciri, Ashley Mosuro, Victoria Johnston, Becky Evangelakos, Nigel Leung, Abi Ramanan, Sailesh Pati, Charlie Taylor, Taylor Applebaum, Josh Abramson, Doug Fritz, Filip Radlinski, Sam Blackwell, James King, Jack Mason, Agata Laydon, Roz Onions, Anna Trostanetski, Richard Green, Artem Sobolev, Ottavia Bertolli, Joshua Pan, Massimiliano Ciaramita, Zoi Tsangalidou, Sukhdeep Singh, Ngân Võ, Uchechi Okereke, Rebecca Bland, Alex Wilkins, Chris Kwaku-Abdullahi, Rajesh Jayaram, Santiago Balseiro, Vincent Cohen-Addad, Drew Tyler, Yunhan Xu, Sebastian Nowozin 和 Pushmeet Kohli，以及我们在大流行科学研究所、赛恩斯伯里实验室、未来作物研究所（和诺丁汉大学的 Sean Mayes）以及杜克大学的研究合作者。

---

## 参考文献

*整理数据集查看器示例中显示的论文：Jiunn-Cheng Lin, Chih-Ming Chiu, Yu-Jen Lin, 和 Wan-Yu Liu 的“[Thinning Effects on Biomass and Carbon Stock for Young Taiwania Plantations](https://doi.org/10.1038/s41598-018-21510-x)”，Scientific Reports 8, 3070 (2018)（[PMC5814411](https://pmc.ncbi.nlm.nih.gov/articles/PMC5814411/)），© 作者 2018，根据 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。*

*引用检查查看器示例中显示的论文：Taylor Applebaum 等人的“[Google DeepMind Science Skills for Antigravity: Towards efficient and reliable scientific workflows.](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_skills_for_antigravity_towards_efficient_and_reliable_scientific_workflows.pdf)”，Google DeepMind，2026年5月。*
