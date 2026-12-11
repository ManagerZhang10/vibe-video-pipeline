<div align="center">

# vibe-video-pipeline

### 说一句选题，AI 做出一条讲得清的知识视频

跟 Claude Code 或 Codex 说「做一条讲 ××× 的视频」，它按 **7 道工序**做到出片。<br>
每道工序交一个页面给你看，**你点头才往下走**。不用剪辑软件，也不用视频生成模型。

[![license](https://img.shields.io/badge/license-MIT-blue)](LICENSE) [![stars](https://img.shields.io/github/stars/ManagerZhang10/vibe-video-pipeline?style=social)](https://github.com/ManagerZhang10/vibe-video-pipeline) [![Claude Code](https://img.shields.io/badge/Claude_Code-skill-d97757)](#两分钟装好) [![Codex](https://img.shields.io/badge/Codex-skill-111)](#两分钟装好)

<img src="docs/media/readme/reel.gif" width="100%" alt="用它做出、已经发布的样片">

<sub>都是用它做出来、已经发布的片子，画面全是 agent 写的 HTML 动效。<a href="#样片">看有声完整版 ↓</a></sub>

<br>

| 🎬 **想自己做视频** | 🔧 **在做 AI 视频工具 / 看这条赛道** |
| :--- | :--- |
| [样片](#样片) · [一条要花多少](#做一条要什么) · [7 道工序](#7-道工序你只在关键处拍板) · [**两分钟装好**](#两分钟装好) | [做下来，我们对 agent 做视频的 5 个判断](#给做工具的人5-个判断) |

</div>

---

## 样片

已发布的 AI 讲解样片（点开在抖音听有声完整版）：

1. [生成式模型是如何生图的？](https://www.douyin.com/video/7699898193374416169)
2. [15 分钟看懂多模态大模型怎么看图](https://www.douyin.com/video/7702450086890048768)
3. [文生图 / 图生图架构有何区别？](https://www.douyin.com/video/7702076331831446827)
4. VAR 如何拿下 NeurIPS 最佳论文（带真人对口型小窗，暂无公开链接）
5. [RL 怎么用到生图模型上？](https://www.douyin.com/video/7702075256118316298)
6. [蒸馏怎么让生图只走 4 步？](https://www.douyin.com/video/7703591194940509481)

**不只讲 AI。** 下面三条各 20 秒，都从一句选题开始由 agent 做完；角落的圆形头像是「头像主持人」，不想露脸时用它代替真人。

| 历史 | 财经 | 心理 |
| :---: | :---: | :---: |
| <a href="docs/media/demos/history.mp4"><img src="docs/media/demos/history.gif" width="240"></a> | <a href="docs/media/demos/finance.mp4"><img src="docs/media/demos/finance.gif" width="240"></a> | <a href="docs/media/demos/psych.mp4"><img src="docs/media/demos/psych.gif" width="240"></a> |
| [赤壁之战：八十万大军怎么输给几万人](docs/media/demos/history.mp4) | [英伟达：营收翻倍，股价为何还跌](docs/media/demos/finance.mp4) | [乌合之众：聪明人一进人群为什么变笨](docs/media/demos/psych.mp4) |

<sub>点标题看有声版。片中论文插图、模型演示片段版权归原作者。更多动效：姊妹项目 <a href="https://github.com/ManagerZhang10/vividpaper">VividPaper</a>，3 分钟动画读经典论文。</sub>

## 做一条要什么

| ⏱ 约 1 小时 | ✅ 7 次点头 | 💰 订阅之外默认 0 元 | 💻 Mac / Linux |
| :--- | :--- | :--- | :--- |
| 大部分时间 agent 自己跑，你只在交付处看 | 每道工序交一个页面，你说「可以」才往下 | 配音默认用免费机器声；声音克隆、对口型可选，按用量付费 | Windows 用 WSL；要一个能用 Claude Code 或 Codex 的订阅 |

## 7 道工序：你只在关键处拍板

「一句话出片」一次生成整条，哪里不对只能整条重来。这里反过来：**改稿最便宜，改画面次之，重新配音最贵**，所以先把讲什么定死，再动画面，最后才配音渲染。

| | 工序 | 它做什么 | 你要做的 |
| :---: | --- | --- | --- |
| ① | 选题判断 | 讲什么、给谁看、值不值得做 | **定：做不做** |
| ② | 审稿定主线 | 一句话主线；每个数字都要在事实表里找得到出处 | **定：主线和稿子** |
| ③ | 分镜 | 三版风格并排，选一版再出关键帧 | **定：画风** |
| ④ | 观众试映 | 几个 AI 各扮一类观众，标出哪句想划走、哪里没听懂 | 看被点名的句子 |
| ⑤ | 开头动效 | 第 0 秒开口，5 秒内摆出问题 | 看前 5 秒 |
| ⑥ | 整片动效 | 网页里直接播，满意了才渲染 | 看整片预览 |
| ⑦ | 配音出片 | 配音、配乐、封面、文案；另一个模型只看成片做选择题，答不上来就是没讲清 | 拿成片 |

<table>
<tr>
<td width="50%"><img src="docs/media/readme/overview.jpg" alt="选题概览页"></td>
<td width="50%"><img src="docs/media/readme/storyboard.jpg" alt="分镜页"></td>
</tr>
<tr>
<td><b>选题概览页（①②）</b><br>一屏看完主线、观众、事实和出处、每幕多长</td>
<td><b>分镜页（③）</b><br>每句口播配一张真实画面，哪里不对直接说「第几句」</td>
</tr>
</table>

所有页面收在项目的工作台 `workbench.html` 里（单文件、离线可开），改动汇总成一键「复制给 Claude」。

## 两分钟装好

<details>
<summary>先认几个词（没接触过的点开）</summary>

- **Claude Code / Codex**：能在你电脑上写代码、跑命令的 AI 助手，在终端里对话，按月订阅（价位以官网为准）。
- **agent**：这种会自己动手干活的 AI。
- **skill**：教 agent 做某件事的一套说明书和工具，本仓库就是一个。
- **HTML 动效**：用网页技术写出来的动画，逐帧渲染成视频。
- **vk doctor**：本项目自带的体检命令，告诉你电脑还缺什么。
- **WSL**：Windows 自带的小 Linux 环境，[微软安装说明](https://learn.microsoft.com/zh-cn/windows/wsl/install)。

</details>

**推荐：让 AI 帮你装。** 把下面这句话复制给 Claude Code 或 Codex：

```text
从 https://github.com/ManagerZhang10/vibe-video-pipeline 安装 vibe-video-pipeline 这个 skill，装好后运行 vk doctor 告诉我还缺什么，并帮我补齐。
```

装好后跟它说：**「做一条讲 ××× 的知识视频」**。完全没用过命令行？照着 [上手指南](docs/上手指南.md) 一步步来，Mac 和 Windows 各一套。

<details>
<summary>会用命令行的话，自己装</summary>

```bash
git clone https://github.com/ManagerZhang10/vibe-video-pipeline.git
ln -s "$PWD/vibe-video-pipeline/skills/vibe-video-pipeline" ~/.claude/skills/vibe-video-pipeline
./vibe-video-pipeline/skills/vibe-video-pipeline/scripts/vk doctor   # 看还缺什么
```

需要 Node 22+、Python 3.10+、ffmpeg，缺了 `vk doctor` 会告诉你。

</details>

<details>
<summary>不想装整套？先用单点工具（复制给任何一个 AI 都能用）</summary>

- **开头 5 秒自检**：把稿子前三句贴给 AI，按 [checklist](skills/vibe-video-pipeline/references/06-checklist.md) 的「开头」一节逐条检查。
- **查稿子的口播腔和术语**：按 checklist 的「稿子」一节。
- **看片挑毛病**：[毛病对照表](skills/vibe-video-pipeline/references/07-毛病对照表.md)：「看到什么 → 多半因为 → 怎么改」，附可直接复制给 agent 的返工指令。

</details>

<details>
<summary>进阶：用自己的声音、加真人出镜</summary>

| 想要 | 推荐 | 说明 |
| --- | --- | --- |
| 用自己的声音 | **MiniMax** 声音克隆 | 录一小段声音就能克隆，按字数计费；官方接口或 fal 都能调，密钥放环境变量 |
| 画面一角有个会说话的「自己」 | **sync-3**（sync.so）对口型 | 只录一次几十秒的出镜底片，之后每期按新稿子只改嘴型 |

露脸放在开场设问、章节标题、转折和收尾这几句，约占全片两成，其余时间画面让给动效。接入方法见 [`05-配音配乐`](skills/vibe-video-pipeline/references/05-配音配乐.md)、[`09-真人出镜`](skills/vibe-video-pipeline/references/09-真人出镜.md)。

</details>

## 交给你之前，它先自己挑毛病

<p align="center"><img src="docs/media/anim/gate.gif" width="640" alt="自动检查：第 0 秒没开口、空屏一帧，都会被拦下"></p>

| 层 | 谁查 | 查什么 |
| --- | --- | --- |
| 程序检查 | 纯代码（`vk check`、`vk qa`） | 定义了 40 项，15 项已能跑、3 项部分能跑：第 0 秒开口、首帧黑屏、空屏、画面卡住、字太多、安全区、多音字读音、断句、语速；其余写好了阈值，脚本陆续补 |
| 逐条核对 | 模型判、人抽查 | 按这期稿子列知识点清单，逐条看讲到没有、讲对没有、演出来没有；另一个模型只看成片做 8–15 道选择题 |
| 审看 | 人 / 模型 | 开头抓力、大白话、画面、故事性、声音，用来找问题，不定生死 |

完整清单：[06-checklist.md](skills/vibe-video-pipeline/references/06-checklist.md)。三层结构参考了论文 [VibeVideoBench](https://arxiv.org/abs/2610.35864)，条文按我们的生产经验重写。画面是 HTML 动效，每一帧都能重算，改一句话只重渲那一段，拼接处逐帧比对。

---

## 给做工具的人：5 个判断

> 写给做 AI 视频工具、做模型、或在看这条赛道的人。这条流水线为什么拆成 7 道、哪几步非要人拍板，本身就是一份「模型现在哪里还不行」的清单。都是一个人做内容时的实测和观察，归类是作者自己做的，没有做统计检验，当线索用，不当结论；每条附仓库里的出处，可以自己核。

**1. 难的是「讲什么」，不是「画出来」。**
回看人给的修改意见，大头落在定主线和讲什么，其次是视觉；格式、事实、做坏、配音读错这几类只占一成多，本该由工具在给人看之前清掉。
→ 所以人只在选题、主线、画风上拍板，查错尽量写成脚本。**缺口：** 帮人想清楚「这期讲什么、给谁看」的工具，比更好看的画面更稀缺。
<sub>出处：[docs/自媒体运营经验.md](docs/自媒体运营经验.md) 第 31 条</sub>

**2. 规则塞进生成提示，片子反而变差。**
把一长串规则放进写稿、做画面的提示里，agent 会把新要求理解成「在旧版上换皮」，连续几轮做出同一个样子。
→ 所以生成时只给主线、每幕要让观众看懂什么、规格；规则只在验收时用。**缺口：** 能守住一长串约束、又不把产出收敛成一个样子的生成。
<sub>出处：[06-checklist.md](skills/vibe-video-pipeline/references/06-checklist.md) 开头「它只用于验收」</sub>

**3. 模型打分预测不了流量。**
让模型扮观众，给出的质量分、完播和点赞概率，实测和线上数据基本无关，分数都挤在中间。它真正有用的是指出「第几句想划走、哪个词没听懂」。
→ 所以 AI 观众试映只当镜子，不当评委；只信多个角色反复点名的句子。**缺口：** 和真实观众行为对得上的观众模拟。
<sub>出处：[10-观众模拟.md](skills/vibe-video-pipeline/references/10-观众模拟.md) 第 6 节</sub>

**4. 视觉模型还看不懂「动」。**
看静帧会把左右方位看反，数不对是第几句，看不到动效就脑补「它会怎么动」。动效好不好，目前只能人看预览。
→ 所以每张图前标好句号和字幕再给模型；动效验收留给人。**缺口：** 能看懂动效时序、判断「这一下动得对不对」的视频理解。
<sub>出处：[10-观众模拟.md](skills/vibe-video-pipeline/references/10-观众模拟.md) 第 5 节「已知会误判的地方」</sub>

**5. 能写成代码的，就别交给模型判。**
64 条验收里，40 条是纯代码就能判的硬项，其中 15 条已经能跑、3 条部分能跑，22 条写好了阈值、脚本待补。画面是 HTML 动效，每一帧都能重算，所以改一句只重渲那一段。
→ 所以先跑程序检查清零，再花模型和人的注意力。我们选 HTML 动效而不是视频生成，一个原因就是可重算、可局部改。**缺口：** 可复现、能局部修改的视频生成；以及把剩下 22 条检查做成通用工具。
<sub>出处：[06-checklist.md](skills/vibe-video-pipeline/references/06-checklist.md) 第一部分（A01–A40，每条标了已有 / 待实现）、[07-毛病对照表.md](skills/vibe-video-pipeline/references/07-毛病对照表.md)</sub>

| 交给模型 | 交给代码 | 留给人 |
| --- | --- | --- |
| 写稿、改稿<br>写 HTML 动效<br>配音、配乐、封面、文案<br>扮观众挑毛病 | 开口时间、首帧黑屏<br>空屏、卡住、字太多<br>读音、断句、语速<br>局部重渲、拼接比对 | 选题和主线<br>画风三选一<br>动效看着顺不顺<br>最后点「发布」 |

在做相关产品、模型或投资？每一步的输入输出都是公开的文件格式，欢迎[开 Issue](https://github.com/ManagerZhang10/vibe-video-pipeline/issues) 交流。

---

## 常见问题

<details>
<summary><b>不会写代码能用吗？</b></summary>

能。代码是 agent 写的，你只在 7 道工序的交付处看和拍板。需要会装 Claude Code 或 Codex，[上手指南](docs/上手指南.md)里有逐步说明。
</details>

<details>
<summary><b>只能做 AI 题材吗？</b></summary>

不是。上面就有历史、财经、心理的样片；流程和检查对任何知识讲解都适用。不太适合的是纯实拍、Vlog、街采，以及要逐帧手工精修特效的商业片。
</details>

<details>
<summary><b>和一句话出片的 AI 视频工具有什么区别？</b></summary>

一句话出片一次生成整条，不对只能整条重来。这里每道工序单独交付、单独把关，问题在最便宜的一步就被拦下；画面是按这期内容现写的 HTML 动效，不是套固定模板。配色、字体、字幕、片头片尾都是配置项。
</details>

<details>
<summary><b>片子能直接发吗？</b></summary>

能。成片、封面、标题、文案都会给你；发布这一步留给你自己。更多做知识类短视频的通用经验（平台怎么分流量、怎么选题、看什么数据）：[docs/自媒体运营经验.md](docs/自媒体运营经验.md)。
</details>

---

<div align="center">

觉得有用就点右上角 ⭐ **Star**，能让更多做知识内容的人看到它。

[官网](https://managerzhang10.github.io/vibe-video-pipeline/) · [English](https://managerzhang10.github.io/vibe-video-pipeline/en/) · [抖音 / 小红书：张指导 大模型笔记](https://www.douyin.com/user/MS4wLjABAAAAgw1syzYP78LpwSXBc0uJh84JMedDXa-ed-53SY_4VNBiK0lTimJR2qkebh0M-2km)

<sub>代码与文档 MIT。样片中的论文插图、模型演示片段版权归原作者，仅作展示。作者：张指导</sub>

</div>
