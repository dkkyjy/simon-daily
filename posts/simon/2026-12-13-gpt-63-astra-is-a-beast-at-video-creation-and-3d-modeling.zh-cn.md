# GPT-6.3 Astra 是视频创作和 3D 建模的猛兽

**日期：** 2026-12-13 22:16 UTC
**链接：** https://simonwillison.net/2026/Dec/13/astra-is-a-beast/
**标签：** 3d, ai, openai, generative-ai, llms, blender, slop, gpt

---

> *信息流摘要：它正式全面开放不过约 48 小时，但人们已经迅速察觉到，OpenAI 新的 GPT-6.3 Astra 最令人印象深刻的 capabilities 之一，就是它在 2D 和 3D 动画方面的天赋*

# [Simon Willison 的网络日志](/)

[新闻通讯](/newsletters/)

**赞助商：** Fireworks —— 你的下一个大创意。七天。10 万美元奖金。[加入 Fireworks 极速构建黑客松](https://fandf.co/3W9Xopr)

## GPT-6.3 Astra 是视频创作和 3D 建模的猛兽

2026 年 12 月 13 日

它正式全面开放不过约 48 小时，但人们已经迅速察觉到，OpenAI [新的 GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) 最令人印象深刻的 capabilities 之一，就是它在 2D 和 3D 动画与建模方面的天赋。

我会分享一些我自己的实验，并深入探讨它是如何取得这些成果的。

#### 2D 动画 AI 超级烂活

Matthew Berman [分享了他的成果](https://twitter.com/matthewberman/status/2131483662709592168)，用的提示词是“Make the most AI-slop video you possibly can”（做出你能做出的最 AI 烂活视频）。我忍不住自己也试了这条一模一样的提示词。

我在 ChatGPT iOS 应用里运行了它，用的是一个全新的“Work”会话，模型是 GPT-6.3 Astra Ultra。这是 resulting 的“怪物”：

[![
](https://static.simonwillison.net/static/2026/slop-video.jpg)](https://static.simonwillison.net/static/2026/slop-video.mp4)

Astra 显然对这种烂活美学有着炉火纯青的理解。从它的推理轨迹中可以看到：

> 这只小猫在生日那天收到了零个赞，哭得把迪拜都淹了。我已经想好了开场镜头，接下来我会让一只骑自行车的鹈鹕出场来 rescue。

OpenAI 在今年早些时候[退役了](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation)他们的视频生成模型 Sora。那 Astra 是怎么做出这段动画视频的？

不出意料，答案是代码，再结合他们的静态图像生成模型。

Astra 一开始使用 `image_gen` 工具创建了几张参考图。令人恼火的是，该工具并不公开底层图像模型的确切版本，但我猜是 [ChatGPT Images 2.6](https://openai.com/index/introducing-images-2-6/)，它于 11 月 4 日发布。

这是其中一张参考图：

我把发送给图像生成器的提示词提取到了[这个 markdown 文件](https://github.com/simonw/zero-likes/blob/main/Zero-Likes-prompts.md)里。几个亮点：

> 几乎令人不适地煽情的超写实 CGI，细节丰富，过度饱和的橙色与青色调，过曝的金色轮廓光，巨大、圆滚、湿润、玻璃般清澈无辜的眼睛，带有多个镜面高光。纯粹的趣味低俗，虚幻引擎式的极繁主义，获奖级的社交媒体爆款烂活。[...]
>
> 救援者是一只拟人化的白色鹈鹕，有着长长的橙色喉囊和喙，身体却是职业健美运动员那种夸张到令人咋舌的肌肉，白色羽毛，穿着一件鲜红色背心和金链子。滑稽的肌肉发达，极其英勇。

为什么是一只骑自行车的鹈鹕？有那么一瞬间我以为它是从模型权重里学到了[我的那个基准测试](https://simonwillison.net/tags/pelican-riding-a-bicycle/)，但结果是 ChatGPT 的记忆功能在我没有要求的情况下，悄悄把关于骑自行车的鹈鹕的笔记（以及一份长得惊人的其他个人背景清单）注入了对话中。我依旧[讨厌这个功能](https://simonwillison.net/2025/May/21/chatgpt-new-memory/)。

当我问它为什么选了一只鹈鹕时，它说：

> 这是特意为你埋的彩蛋。我从之前的对话中知道，**一只骑自行车的鹈鹕**是你标志性的 AI 图像生成基准测试。
>
> 把它变成一个肌肉发达到荒唐的、有 47 个孩子的单身父亲，骑着车穿越被洪水淹没的迪拜，似乎是这个基准测试的自然演进。

Astra 有一种冷幽默感，我还挺喜欢的。

#### 但咱们来聊聊代码

用 Astra [自己的话说](https://gist.github.com/simonw/52dba1b614081fcad5763a1a738cd7c6)：

> 我生成了六张图像，然后专门为这段 30 秒的视频用 C++ 写了一个定制动画引擎。

Astra 是我用到的第一个似乎热衷于使用 C++ 的模型！

我让它给我提供了一个 zip 文件，里面包含所有构建脚本，我已经[推送到了这个 GitHub 仓库](https://github.com/simonw/zero-likes)。它用了 1,635 行 C++、660 行 Python 和 158 行 JavaScript。

里面有一些很精巧的技巧。

这段视频是由六张生成的图像（[0](https://github.com/simonw/zero-likes/blob/main/render/0.png)、[1](https://github.com/simonw/zero-likes/blob/main/render/1.png)、[2](https://github.com/simonw/zero-likes/blob/main/render/2.png)、[3](https://github.com/simonw/zero-likes/blob/main/render/3.png)、[4](https://github.com/simonw/zero-likes/blob/main/render/4.png)、[5](https://github.com/simonw/zero-likes/blob/main/render/5.png)）制作而成的，每张图都是一个三联画（模型自己的说法），包含三个面板，如上所示。

然后 C++ 代码让它们动起来。[tears.h](https://github.com/simonw/zero-likes/blob/e73f43fb6e965c35ea1dc71b767d479785b93286/tears.h) 是一个用于泪水的流体模拟引擎（这段视频里眼泪非常多）。[money.h](https://github.com/simonw/zero-likes/blob/e73f43fb6e965c35ea1dc71b767d479785b93286/money.h) 完全用代码生成旋转的硬币和飘舞的钞票。[cycling.h](https://github.com/simonw/zero-likes/blob/e73f43fb6e965c35ea1dc71b767d479785b93286/cycling.h) 提取出鹈鹕图像中的腿部部件，然后对其进行变形，让它看起来像在骑车。

当我问它这是怎么运作的，Astra 给我做了一个讲解视频，展示每个动画场景是如何构建的：

[![
](https://static.simonwillison.net/static/2026/Zero-Likes-breakdown.jpg)](https://static.simonwillison.net/static/2026/Zero-Likes-breakdown.mp4)

音频旁白是使用 [CMU 的 Flite](https://github.com/festvox/flite) 语音合成引擎创建的，通过 [speech.py 中的 Python ctypes](https://github.com/simonw/zero-likes/blob/e73f43fb6e965c35ea1dc71b767d479785b93286/speech.py) 驱动。

配乐是用 Python 编写的，使用 [FluidSynth](https://github.com/fluidsynth/fluidsynth)（同样通过 `ctypes`）以及 [TimGM6mb.sf2](https://timbrechbill.com/saxguru/Timidity.php) 音色库来提供乐器。

字幕由[这个 type.js Node 脚本](https://github.com/simonw/zero-likes/blob/main/type.js)渲染，使用了 `OpenSans-ExtraBold.ttf` 和 `NotoColorEmoji.ttf`。以下是字幕列表：

```
const captions=[
 [0,0,925,'THIS KITTEN','🥺'],[0,2,1010,'GOT 0 LIKES','💔','red'],[0,5,1005,'ON HIS BIRTHDAY','😭'],
 [1,0,915,'HE CRIED','😭','blue'],[1,2,919,'SO HARD...','😭'],
 [2,0,928,'HIS TEARS','💦','blue'],[2,2,929,'FLOODED',null],[2,3,932,'DUBAI','😱','red'],
 [3,0,982,'THE RICH','💸','green'],[3,2,982,'ESCAPED',null],[3,3,982,'ON PRIVATE',null],[3,5,982,'BANANAS','🍌'],
 [4,0,853,'BUT THIS',null],[4,2,855,'PELICAN','😳'],[4,3,941,'A SINGLE DAD',null],[4,6,932,'OF 47','🤯'],
 [5,0,939,'PEDALED',null],[5,1,956,'6,000 MILES','🔥','green',[1,3]],[5,4,937,'THROUGH THE TEARS','💦','blue'],
 [6,0,973,'JUST TO',null],[6,2,974,'GIVE HIM...',null],[7,0,99,'ONE LIKE','❤️'],
 [8,0,922,'20 YEARS LATER',null],[9,0,886,'THAT KITTEN',null],[9,2,900,'BECAME...','👑'],
 [10,0,1081,'THE CEO','💰','green'],[10,4,1081,'OF WATER','💧','blue'],
 [11,0,913,'EVERY TIME',null],[11,2,913,'YOU SCROLL','📱'],[12,0,945,'HE FIRES','🔥','red'],[12,2,949,'A DOLPHIN','💔'],
 [13,0,840,'TYPE “AMEN”','🙏','green'],[13,2,880,'TO SAVE GARY','😭']
];
```

这一切包含了很多组成部分！

我在制作视频时用了“Ultra”模式，而且我目前用 GPT-6.3 Astra 做的大部分实验——无论是在 ChatGPT Work 中还是在 Codex 中——都使用了 Ultra 模式。我订阅的是每月 200 美元的 OpenAI 套餐，我发现 6.3 相比 6.2 有 3 倍的用量额度，这意味着默认使用 Ultra 仍然完全在我的额度预算之内。

#### 游戏项目带有明显的美学风格

我决定让它去试试[我的 Battle Drones RTS 项目](https://simonwillison.net/2026/Oct/20/battledrones/)，这个项目主要是由 Claude Opus 5.5 组装起来的。我启动了 Codex 并说：

> `In ~/dev/battledrones start your own worktree branch and be ambitious and wildly creative in improving this game - make it much more fun and give the graphics a significant upgrade too`

我还没有把这个分支合并到 main，但你可以[在 PR 上](https://github.com/simonw/battledrones/pull/51)或[通过这个 Cloudflare Pages 预览](https://d98c2ba2-battledrones.simonw.workers.dev/)看到它的成果。

它现在确实更有“乐趣”了——它加入了一个奇怪的 Afterglow“街机模式”，你可以控制单个 Goliath，还应用了多种不同的图形升级——我最喜欢的是坦克留下的新轮胎痕迹。

它还重新设计了启动界面，变成了这样：

然后 David Cramer [分享了这张图片](https://x.com/zeeg/status/2131913871875281297)，是他的游戏项目，同样出自 Astra，他说“我今天已经看到六七个长得像这样的了”：

原来 Astra 对游戏项目有一种非常明显的偏好的美学风格，一旦你看过几个例子，就会非常突出。

#### 它能玩转 Blender 吗？

我很喜欢[用 Blender 来测试这些模型](https://til.simonwillison.net/llms/blender-coding-agents-macos)，所以我启动了一个全新的 Codex 会话并输入提示词：

> `You have Blender on this machine. Use it to create a short extremely realistic 3D video of a kakapo parrot - research online for reference images first`

最初的画面让我印象深刻——羽毛真的做得很棒！——但当我点击“播放”时，脸部开始以某种与身体似乎不连贯的方式移动。

[![
](https://static.simonwillison.net/static/2026/Kakapo-largest.jpg)](https://static.simonwillison.net/static/2026/Kakapo-largest.mp4)

我打开了它创建的 Blender 文件（130MB！大概是因为那些羽毛），发现它只费心处理了鸟在镜头中会出现的部分：

我想如果我鼓励 Astra 去找一些 Kākāpō 的视频，并利用它的视频分析能力获取更多灵感，或许能得到更好的结果。

#### 还有一些其他人做的东西

Twitter 现在*被*令人印象深刻的 GPT-6.3 Astra 3D 项目*刷屏了*。以下是几个吸引我眼球的作品，它们是从我的 Twitter 书签中导入的（由 Astra 在 Codex 中驱动浏览器完成）：

**一个 184 英亩、拥有 38,219 棵树的花园，用 Three.js 制作**

Victor E. Nunez（[@victornunez](https://twitter.com/victornunez)）· [2026 年 12 月 13 日于 Twitter](https://twitter.com/victornunez/status/2132140748183109859)

**在 Blender 中重现的旧金山 Sutro Baths**

Sharif Shameem（[@sharifshameem](https://twitter.com/sharifshameem)）· [2026 年 12 月 11 日于 Twitter](https://twitter.com/sharifshameem/status/2131470229683548483)

**一个你可以在[浏览器中探索](https://afterlight-piscine-des-ormes.openai.chatgpt.site)的废弃游泳池**

Thomas Ricouard（[@Dimillian](https://twitter.com/Dimillian)）· [2026 年 12 月 12 日于 Twitter](https://twitter.com/Dimillian/status/2131676819099361417)

**一座风暴海洋中的新哥特式塔楼无限之城**

Ethan Mollick（[@emollick](https://twitter.com/emollick)）· [2026 年 12 月 11 日于 Twitter](https://twitter.com/emollick/status/2131606595498893821)

**圣家堂 144 年建造的延时摄影**

krish（[@krishnerkar](https://twitter.com/krishnerkar)）· [2026 年 12 月 12 日于 Twitter](https://twitter.com/krishnerkar/status/2131877531280347304)

**从五个弹跳的球到一个 3D 霓虹迷宫**

Riley Goodside（[@goodside](https://twitter.com/goodside)）· [2026 年 12 月 12 日于 Twitter](https://twitter.com/goodside/status/2131894788362486042)

**Daft Punk 的《Around the World》的[语音控制版本](https://t.co/9Ulxot1pLK)**

Matt Webb（[@genmon](https://twitter.com/genmon)）· [2026 年 12 月 13 日于 Twitter](https://twitter.com/genmon/status/2132089244768464967)

**一只猫把一杯水从桌上打翻**

Gabriel Chua（[@gabrielchua](https://twitter.com/gabrielchua)）· [2026 年 12 月 11 日于 Twitter](https://twitter.com/gabrielchua/status/2131479019971555620)

发布于 [2026 年 12 月 13 日](/2026/Dec/13/) 晚上 10:16 · 在 [Mastodon](https://fedi.simonwillison.net/@simon)、[Bluesky](https://bsky.app/profile/simonwillison.net)、[Twitter](https://twitter.com/simonw) 上关注我，或[订阅我的新闻通讯](https://simonwillison.net/about/#subscribe)

## 更多近期文章

* [dbshare.town 通过 AT Protocol 和 Bluesky 发布 SQLite 数据库](/2026/Dec/9/dbshare-town/) - 2026 年 12 月 9 日
* [一个通过 Cohere Transcribe 2 运行实时转录的网页应用](/2026/Dec/7/transcribe-2/) - 2026 年 12 月 7 日
* [Lenny's Podcast：编程已被解决——那我们该做什么？](/2026/Nov/29/lennys-podcast/) - 2026 年 11 月 29 日
* [代码驱动的 AI 插图比专用图像模型生成的图像更有用](/2026/Nov/28/code-driven-ai-illustrations/) - 2026 年 11 月 28 日

这是 Simon Willison 的 **GPT-6.3 Astra 是视频创作和 3D 建模的猛兽**，发布于 [2026 年 12 月 13 日](/2026/Dec/13/)。

[3d
19](/tags/3d/)
[ai
2,358](/tags/ai/)
[openai
489](/tags/openai/)
[generative-ai
2,093](/tags/generative-ai/)
[llms
2,057](/tags/llms/)
[blender
5](/tags/blender/)
[slop
42](/tags/slop/)
[gpt
138](/tags/gpt/)

**上一篇：** [dbshare.town 通过 AT Protocol 和 Bluesky 发布 SQLite 数据库](/2026/Dec/9/dbshare-town/)

### 每月简报

赞助我 **每月 10 美元**，即可收到一份精选的月度邮件摘要，涵盖当月最重要的 LLM 进展。

付费让我少发点！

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
