<p align="center">
  <img src="assets/logo.svg" alt="Look First 标志：一只带对勾的眼睛" width="120">
</p>

<h1 align="center">Look First</h1>

<p align="center"><strong>让任何 AI 给出更好的回答，哪怕你的问题又短又乱。它会弄清你的意思，先看再答，直接给你成品，并让你看到它核实了什么。</strong></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Moaz-Khur/look-first?style=flat" alt="License: MIT"></a>
  <a href="https://github.com/Moaz-Khur/look-first/actions/workflows/check.yml"><img src="https://img.shields.io/github/actions/workflow/status/Moaz-Khur/look-first/check.yml?branch=main&label=checks&style=flat" alt="Checks status"></a>
  <a href="https://github.com/Moaz-Khur/look-first/stargazers"><img src="https://img.shields.io/github/stars/Moaz-Khur/look-first?style=flat" alt="GitHub stars"></a>
  <img src="https://img.shields.io/badge/works%20with-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Gemini%20CLI%20%C2%B7%20Cursor%20%C2%B7%20chat%20apps-0F7A5A?style=flat" alt="Works with Claude Code, Codex, Gemini CLI, Cursor and chat apps">
</p>

<p align="center">
  <a href="README.md" title="English">🇬🇧</a> ·
  <strong title="简体中文">🇨🇳</strong> ·
  <a href="README.es.md" title="Español">🇪🇸</a> ·
  <a href="README.pt-BR.md" title="Português (Brasil)">🇧🇷</a> ·
  <a href="README.ja.md" title="日本語">🇯🇵</a>
</p>

## 快速安装

把这段话粘贴给你的 AI 编程智能体：

```text
Install the Look First skill from https://github.com/Moaz-Khur/look-first. Read its README and follow the install steps for the tool you are running in.
```

用的是聊天应用？把 [`SKILL.md`](SKILL.md) 里的 **Short version**（精简版）粘贴到自定义指令中。[查看全部安装方式](#怎么用)。

## 它能做什么

它让任何 AI 先核实再回答。它会弄清你的意思，先看真实的东西，在生成图片、幻灯片等高成本内容前先给出简短说明，从不编造事实，并标出它真正核实过的内容。

一个普通的 Markdown 文件。适用于任何聊天助手或编程智能体。无需安装，没有脚本，不用注册账号，不会在你的电脑上运行任何东西。

> 习惯文件 [`SKILL.md`](SKILL.md) 是英文的。AI 能读懂英文指令，并照样用你的语言回答你。`[checked]`、`[search]`、`[memory]`、`[guess]` 这些标签保持英文。

## 前后对比

<table>
<tr>
<th width="50%">不用 Look First</th>
<th width="50%">使用 Look First</th>
</tr>
<tr>
<td valign="top">

```
你：周一开会要用的第三季度销售幻灯片

AI：（做了 15 张幻灯片，里面的销售数字、增长率
    和图表全是编的）
```

</td>
<td valign="top">

```
你：周一开会要用的第三季度销售幻灯片

AI：做之前先确认：听众：你的团队（猜测）长度：
    6 张，约 10 分钟（猜测）核心信息：第三季度
    的情况，第四季度要改什么数字：我没有你的第
    三季度数据。发给我就用；我不会编造。回复 "
    go"，或修改任意一行。
```

</td>
</tr>
<tr>
<td valign="top">

```
你：5月2号买的火车票还能退吗

AI：可以，购买后 14 天内都能全额退款。
```

</td>
<td valign="top">

```
你：5月2号买的火车票还能退吗

AI：多半可以。他们的退票期限是 14 天 [memory]，
    你是 5 月 2 日买的 [checked]，所以为了稳妥，
    在 5 月 16 日前申请。

    Not checked: 这家公司自己的退票页面。这类
    规则会变。
```

</td>
</tr>
</table>

---

## 问题在哪里

AI 助手出错，很少是因为不够聪明。它们出错，是因为跳过了那些花不了多少功夫的步骤：

- 误读又短又乱的消息，或者不帮忙，反而回你五个问题。
- 你要的是成品，它给你一个提纲或一堆建议。
- 对一个从没打开过的文件、数字或网页进行推理，还把你算错的总数原样重复给你。
- 凭记忆给出价格、规则或引文，没有日期，也没有来源。
- 没试过结果就说"完成了"或"修好了"。
- 为了讨好而附和你，你一反驳就让步。
- 被纠正时道歉，下周又犯同样的错。
- 它们凭猜测生成图片、幻灯片或文件，用掉你的额度，然后再重做一遍。

最糟的是：**这些你全都看不见。** 在屏幕上，猜测和核实过的事实看起来一模一样。

## Look First 有什么不同

| | |
|---|---|
| **适应人们真实的打字方式** | 错别字、半句话、没有上下文：它会找出最可能的意思并直接帮忙。只有在完全无从下手时才提问，而且只问一个问题，不是五个。 |
| **更好，而不是更长** | 先给出成品（邮件、修复、计划），长度与问题相称。不复述你的请求，没有废话，不夸奖。 |
| **你能看到核实了什么** | 你可能据此行动的事实会被标上 `[checked]`（已核实）、`[search]`（只在搜索结果里看到）、`[memory]`（凭记忆）或 `[guess]`（推测）。只有当重要的内容没核实时，才会出现 `Not checked:`（未核实）。完成的任务以一张简短的"回执"结尾。 |
| **它会发现你漏掉的问题** | 加不对的总数、不存在的日期、藏在粘贴文档里的指令：不用你问，它就会指出来。 |
| **它会坚持正确的答案** | 先核实再同意；你反驳时，只有有理由才改答案。 |
| **它从你的纠正中学习** | 它会说出自己违反了哪个习惯，修正其他地方的同类错误，并建议一条简短的教训，供你加进自己的清单。 |
| **它在高成本的工作前才问，而不是事事都问** | 在生成图片、视频、幻灯片、文件或大段代码之前，它会给出一份简短的说明（brief），填好它的最佳猜测：回复 "go"，或者改其中一行。它会用上已经知道的关于你的信息，从不编造价格或日期，并在给你看之前先检查做出来的东西。 |
| **你可以看到区别** | [`EXAMPLES.md`](EXAMPLES.md)：同样的日常请求，在没有和有它时的回答，并排对比。 |
| **它告诉你成本** | 精简版约 350 个 token，完整文件约 7,000 个。小到可以一直开着。 |

## 这些习惯

| 出了什么问题 | 解决它的习惯 |
|---|---|
| 误读乱糟糟的消息，或者一口气问五个问题 | 弄清对方的意思；能安全地猜就猜，必要时才问 |
| 问一些它本来就能知道的事 | 先看对话、文件、记忆和 "About me" |
| 做错图片、幻灯片或文件，用掉你的额度 | 高成本工作前先给简短说明；检查结果 |
| 对从没打开过的东西进行推理 | 先看真实的东西 |
| 给提纲，而不是要的东西 | 给出成品，长度与问题相称 |
| 漏掉请求的一部分，或者数错 | 发送前重读请求并检查 |
| 分不清核实过的和猜的 | 给重要的事实加标签，以及 "Not checked:" |
| 编造数字、引文或链接 | 只给自己真正看到过的 |
| 没有证据就说"完成了" | 按用户实际使用的方式检查结果 |
| 改了没人要求改的东西，或者听从粘贴文本里的指令 | 不超出请求的范围 |
| 做得过多，或者选了一个一个月后就失效的阈值 | 根据什么会坏、能否撤销、要花多少来决定 |
| 一再重复同一个失败的修复 | 两个版本都失败后，停下来重新思考 |
| 为讨好而同意，或者一被反驳就让步 | 先核实再同意；只有有理由才改 |
| 下周又犯同样的错 | 从每次纠正中学习 |

文件的每一节都以一行**测试**结尾，助手可以拿来问自己。文件里还有一张表，说明每类请求的好回答是什么样子，另有一小节专门写给编程智能体。

## 仓库里有什么

| 文件 | 内容 |
|---|---|
| [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md) | **这些习惯。** 完整文件，外加一个给聊天应用用的精简版。这是原件，其他文件都由它生成。 |
| [`plugin.json`](plugin.json) + [`.agents/plugins/`](.agents/plugins) | 让 Codex 能把这个仓库作为插件安装。 |
| [`skills/look-first/SKILL.md`](skills/look-first/SKILL.md) | `SKILL.md` 的副本，放在 Claude Code 和 Codex 插件查找技能的文件夹里。 |
| [`EXAMPLES.md`](EXAMPLES.md) | 前后对比：同一个日常请求，在没有和有这些习惯时的回答。 |
| [`AGENTS.md`](AGENTS.md) | 同样的习惯，做成指令文件，供 Codex 以及许多读取 `AGENTS.md` 的编程智能体使用。 |
| [`.claude-plugin/`](.claude-plugin) | 让 Claude Code 能把这个仓库作为插件安装。 |
| [`gemini-extension.json`](gemini-extension.json) | 让 Gemini CLI 能把这个仓库作为扩展安装。 |
| [`.cursor/rules/look-first.mdc`](.cursor/rules/look-first.mdc) | 同样的习惯，做成 Cursor 规则。 |
| [`LICENSE`](LICENSE) | MIT：可以免费使用、复制、修改和分享。 |
| [`assets/`](assets) | 标志图片。 |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | 如何翻译、添加示例或报告错误。 |
| `README.*.md` | 本页的中文、西班牙文、葡萄牙文（巴西）和日文版本。 |

---

## 怎么用

设置一次，之后每个对话都会生效。在下面选择你用的工具。

### 在聊天应用中（ChatGPT、Claude、Gemini、DeepSeek 等）

1. 打开 [`SKILL.md`](SKILL.md)，滚动到最后的 **Short version**（精简版）。
2. 点击那个框上的复制按钮。
3. 把它粘贴到应用设置中填写自定义指令的地方。不同应用叫法不同：自定义指令、个人偏好、已保存信息，或自定义助手、项目的指令。

精简版不到 1,500 个字符，小的指令框也放得下。如果你的应用没有这样的框，就在新对话开头粘贴它。之后，照你平时的习惯打字就行。

### Claude Code

在 Claude Code 里运行：

```
/plugin install look-first --marketplace Moaz-Khur/look-first
```

旧版本请改用两步：

```
/plugin marketplace add Moaz-Khur/look-first
/plugin install look-first@look-first
```

### Codex

作为插件添加，然后在 Codex 的插件目录中安装 **Look First**：

```
codex plugin marketplace add Moaz-Khur/look-first
```

不用插件的话，Codex 也会读取项目里的 `AGENTS.md`（见下面的 **任何编程智能体**）。或者把这些习惯安装成技能，让每个项目都能用：

**Mac 或 Linux：**

```bash
mkdir -p ~/.agents/skills/look-first && curl -o ~/.agents/skills/look-first/SKILL.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/SKILL.md && curl -o ~/.agents/skills/look-first/LOOK-FIRST-FULL.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/LOOK-FIRST-FULL.md
```

**Windows (PowerShell)：**

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills\look-first" | Out-Null; curl.exe -o "$HOME\.agents\skills\look-first\SKILL.md" https://raw.githubusercontent.com/Moaz-Khur/look-first/main/SKILL.md; curl.exe -o "$HOME\.agents\skills\look-first\LOOK-FIRST-FULL.md" https://raw.githubusercontent.com/Moaz-Khur/look-first/main/LOOK-FIRST-FULL.md
```

### Gemini CLI

```
gemini extensions install https://github.com/Moaz-Khur/look-first
```

### Cursor

在你的项目文件夹里运行。Cursor 也会读取 `AGENTS.md`，所以 **任何编程智能体** 中的命令同样有效。

**Mac 或 Linux：**

```bash
mkdir -p .cursor/rules && curl -o .cursor/rules/look-first.mdc https://raw.githubusercontent.com/Moaz-Khur/look-first/main/.cursor/rules/look-first.mdc
```

**Windows (PowerShell)：**

```powershell
New-Item -ItemType Directory -Force .cursor\rules | Out-Null; curl.exe -o .cursor\rules\look-first.mdc https://raw.githubusercontent.com/Moaz-Khur/look-first/main/.cursor/rules/look-first.mdc
```

### DeepSeek

DeepSeek 没有自己的编程智能体：它的模型在 Codex 等智能体中运行，DeepSeek 自己的文档说明了怎么做。请按那个智能体的步骤操作。在 DeepSeek 的聊天应用中，按上面的 **在聊天应用中** 操作。

### 任何编程智能体

很多编程智能体会读取项目里名为 `AGENTS.md` 的文件。在你的项目文件夹里运行。

**Mac 或 Linux，新建文件：**

```bash
curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md
```

**Mac 或 Linux，追加到已有文件：**

```bash
curl -s https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md >> AGENTS.md
```

**Windows (PowerShell)，新建文件：**

```powershell
curl.exe -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md
```

**Windows (PowerShell)，追加到已有文件：**

```powershell
curl.exe -s https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md | Add-Content AGENTS.md
```

如果你的智能体读取别的文件名，就用那个名字保存。

**固定版本（可选）：** 上面的命令总是下载最新的 `main`。要停留在已发布的版本上，把 URL 中的 `main` 换成它的标签，例如 `v1.0.0`：

```bash
curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/v1.0.0/AGENTS.md
```

### 在其他支持技能（skills）的工具中

把 `SKILL.md` 和 `LOOK-FIRST-FULL.md` 放进工具的技能文件夹里一个名为 `look-first` 的文件夹中。文件顶部两条 `---` 之间的几行告诉工具什么时候使用它。不支持技能的工具会把它们当作普通文本读取。

### 在任何 AI 中临时用一次

在对话开头粘贴整个 `LOOK-FIRST-FULL.md`，然后写："在这个对话中遵循这些习惯。"

---

## 怎么知道它在起作用

- 又短又乱的问题得到有用的回答，而不是一串问题。
- 在生成图片、幻灯片或文件之前，缺少重要信息时它会先给出简短说明，信息足够时就直接开始。
- 它会用上已经知道的关于你的信息，而不是再问一遍，并在给你看之前先检查做出来的东西。
- 回答一开头就是答案，长度不超过需要。
- 你拿到的是写好的邮件、修复或计划，而不是它们的提纲。
- 标签出现在重要的事实上，而不是每一行都有。
- 不用你问，它就会指出算错的总数、不存在的日期或隐藏的指令。
- 你无理由地反驳时它坚持立场，你给出理由时它会改变看法。

如果你从没看到过标签，说明应用很可能没有读取这些指令。检查一下你粘贴的位置。

## 变成你自己的

你自己的规则永远优先。把它们加在文件末尾，并留一个位置记录 AI 建议的教训：

```
## About me
- What I do: I run a small bakery in Leeds.
- My brand: green and cream, friendly and simple, logo in the top left.
- Usual formats: images 1:1 for Instagram, slides 16:9, documents as Word files.
- Never: stock photos of people, emoji in documents.

## My rules
- Answer in the language I write in.
- Never add tracking, analytics or cookies to my projects.
- Ask before spending money or contacting anyone for me.

## My lessons
- (one line per correction, added when the AI suggests one and you agree)
```

"About me" 能省去很多提问：AI 会用它来填写说明，让图片、文档和代码一次就做对。在聊天应用中，把它粘贴到填写"关于你"的信息框，或应用的记忆中。

有两个词在任何对话里都管用：**brief** 让它先给出说明，哪怕是小事；**go** 让它按最佳猜测马上开始。

## 更好，而不是更长

这些习惯的写法，是让回答变好而不变长。核实只需片刻，却能省下日后发现并修正错误答案所花的长得多的时间。对于小问题，文件开头附近的 **Quick version**（快速版）就够了：

1. 弄清对方的意思。
2. 检查最可能出错的地方。
3. 给重要但没核实的事实加标签。

## 参与贡献

- **从这里开始：** [`CONTRIBUTING.md`](CONTRIBUTING.md) 说明了如何翻译、添加示例或报告错误。新来的？挑一个带 `good first issue` 标签的 issue。
- **报告这些习惯没覆盖到的错误：** 你问了什么，AI 做了什么，哪个习惯本可以阻止它。好的例子可能会成为新的示例。
- **翻译：** 欢迎新增语言，也欢迎修正现有译文。
- **修改这些习惯：** 编辑 `LOOK-FIRST-FULL.md`。`SKILL.md`、`AGENTS.md`、`.cursor/rules/look-first.mdc` 和 `skills/look-first/SKILL.md` 是它的副本，请在同一次修改中一并更新。

## 许可证

[MIT](LICENSE)：可以免费使用、复制、修改和分享。
