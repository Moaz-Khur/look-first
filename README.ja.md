<p align="center">
  <img src="assets/logo.svg" alt="Look First のロゴ：チェックマーク付きの目" width="120">
</p>

<h1 align="center">Look First</h1>

<p align="center"><strong>短くて雑な質問でも、どんな AI からでもより良い回答を。言いたいことを読み取り、答える前に確かめ、完成したものを渡し、何を確認したかを見せてくれます。</strong></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Moaz-Khur/look-first?style=flat" alt="License: MIT"></a>
  <a href="https://github.com/Moaz-Khur/look-first/actions/workflows/check.yml"><img src="https://img.shields.io/github/actions/workflow/status/Moaz-Khur/look-first/check.yml?branch=main&label=checks&style=flat" alt="Checks status"></a>
  <a href="https://github.com/Moaz-Khur/look-first/stargazers"><img src="https://img.shields.io/github/stars/Moaz-Khur/look-first?style=flat" alt="GitHub stars"></a>
  <img src="https://img.shields.io/badge/works%20with-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Gemini%20CLI%20%C2%B7%20Cursor%20%C2%B7%20chat%20apps-0F7A5A?style=flat" alt="Works with Claude Code, Codex, Gemini CLI, Cursor and chat apps">
</p>

<p align="center">
  <a href="README.md" title="English">🇬🇧</a> ·
  <a href="README.zh-CN.md" title="简体中文">🇨🇳</a> ·
  <a href="README.es.md" title="Español">🇪🇸</a> ·
  <a href="README.pt-BR.md" title="Português (Brasil)">🇧🇷</a> ·
  <strong title="日本語">🇯🇵</strong>
</p>

## クイックインストール

AI コーディングエージェントにこれを貼り付けます：

```text
Install the Look First skill from https://github.com/Moaz-Khur/look-first. Read its README and follow the install steps for the tool you are running in.
```

チャットアプリを使っているなら、[`SKILL.md`](SKILL.md) の **Short version**（短縮版）をカスタム指示に貼り付けてください。[すべてのインストール方法](#使い方)。

## 何をするか

どんな AI にも、答える前に確かめさせます。言いたいことを読み取り、実物を見て、画像やスライドのようにコストのかかる作業の前には短い確認メモを見せ、事実を作り上げず、実際に確認したことに印を付けます。

**短くて雑な質問でも、どんな AI からでもより良い回答を。言いたいことを読み取り、答える前に確かめ、完成したものを渡し、何を確認したかを見せてくれます。**  ただの Markdown ファイル 1 つ。どのチャットアシスタントでもコーディングエージェントでも使えます。インストール不要、スクリプトなし、アカウント不要、あなたのコンピューターで何かが動くこともありません。

> 習慣ファイル [`SKILL.md`](SKILL.md) は英語で書かれています。AI は英語の指示を理解し、そのままあなたの言語で答えてくれます。`[checked]`、`[search]`、`[memory]`、`[guess]` のタグは英語のままです。

## ビフォー・アフター

<table>
<tr>
<th width="50%">Look First なし</th>
<th width="50%">Look First あり</th>
</tr>
<tr>
<td valign="top">

```
あなた：月曜の会議用に第3四半期の売上スライド
        ほしい

AI：  （売上の数字、成長率、グラフ入りのスライ
      ドを 15 枚作る。すべて作り話）
```

</td>
<td valign="top">

```
あなた：月曜の会議用に第3四半期の売上スライド
        ほしい

AI：  作る前に確認です：対象：あなたのチーム（
      推測）長さ：6 枚、約 10 分（推測）要点：
      第3四半期の結果と、第4四半期に変えること
      数字：第3四半期のデータがありません。送
      ってもらえれば使います。作り話はしません
      。「go」と返すか、どの行でも直してくださ
      い。
```

</td>
</tr>
<tr>
<td valign="top">

```
あなた：5月2日に買った電車のきっぷまだ払い戻し
        できる？

AI：  はい、購入から 14 日以内なら全額払い戻し
      できます。
```

</td>
<td valign="top">

```
あなた：5月2日に買った電車のきっぷまだ払い戻し
        できる？

AI：  たぶんできます。払い戻し期限は 14 日
      [memory]、購入日は 5 月 2 日 [checked]
      なので、念のため 5 月 16 日までに申し込
      んでください。

      Not checked: その会社自身の払い戻しペー
      ジ。こうした規則は変わります。
```

</td>
</tr>
</table>

---

## 何が問題なのか

AI アシスタントが間違えるのは、賢さが足りないからではほとんどありません。手間のかからない手順を飛ばすから間違えるのです：

- 短い・雑なメッセージを読み違えたり、助ける代わりに 5 つも質問を返したりする。
- 完成品を頼んだのに、構成案やアドバイスを返してくる。
- 開いてもいないファイル、数字、ウェブページについて推論し、あなたの間違った合計をそのまま繰り返す。
- 価格、規則、引用を記憶だけで答え、日付も出典もない。
- 結果を試さずに「完了しました」「直しました」と言う。
- 感じよくするために同意し、反論されるとすぐ折れる。
- 訂正されると謝り、翌週また同じ間違いをする。
- 当て推量で画像やスライドやファイルを作り、利用上限を使い切ってから作り直す。

そして最悪なのは、**そのどれもあなたには見えない**ことです。画面の上では、推測と確認済みの事実がまったく同じに見えます。

## Look First の違い

| | |
|---|---|
| **人が実際に打つ文章に対応** | 打ち間違い、途中で切れた文、文脈なし：いちばんありそうな意味を読み取って助けます。手がかりがまったくないときだけ質問し、それも 5 つではなく 1 つです。 |
| **長くではなく、良く** | まず完成したメール、修正、計画を、質問に合った長さで。依頼の繰り返しも、水増しも、お世辞もなし。 |
| **何を確認したかが見える** | あなたが行動の根拠にしそうな事実に `[checked]`（確認済み）、`[search]`（検索結果で見ただけ）、`[memory]`（記憶）、`[guess]`（推測）のタグが付きます。`Not checked:`（未確認）は、重要なことが確認できていないときだけ出ます。完了した作業は短い「レシート」で終わります。 |
| **見落としに気づく** | 合わない合計、存在しない日付、貼り付けた文書に隠れた指示：頼まれなくても指摘します。 |
| **正しい答えを守る** | 同意する前に確認し、反論されても理由があるときだけ答えを変えます。 |
| **訂正から学ぶ** | どの習慣を破ったかを言い、同じ間違いをほかの場所でも直し、あなた自身のリストに加える短い教訓を提案します。 |
| **何でも聞くのではなく、コストのかかる作業の前に聞く** | 画像、動画、スライド、ファイル、大きなコードの前に、最善の推測を書き込んだ短い確認メモ（brief）を見せます。「go」と返すか、1 行だけ直せば OK。あなたについてすでに知っていることを使い、価格や日付を作り上げず、作ったものを見せる前に確認します。 |
| **違いが見える** | [`EXAMPLES.md`](EXAMPLES.md)：日常の依頼に、これなし・ありで答えた例を並べて比較。 |
| **コストを明示** | 短縮版は約 350 トークン、ファイル全体で約 7,000 トークン。常にオンにしておける小ささです。 |

## 習慣

| 何がまずいか | それを直す習慣 |
|---|---|
| 雑なメッセージを読み違える、または 5 つも質問する | 言いたいことを読み取る。安全なら推測し、必要なときだけ聞く |
| すでに分かるはずのことを聞く | まず会話、ファイル、メモリー、「About me」を見る |
| 画像、スライド、ファイルを間違えて作り、上限を使い切る | コストのかかる作業の前に短い確認メモを見せ、結果を確認する |
| 開いてもいないものについて推論する | まず本物を見る |
| 頼まれたものの代わりに構成案を出す | 質問に合った長さで、完成したものを渡す |
| 依頼の一部を飛ばす、数え間違える | 送る前に依頼を読み直して確認する |
| 確認済みと推測の区別がつかない | 大事な事実にタグ、そして「Not checked:」 |
| 数字、引用、リンクをでっち上げる | 実際に見たものだけを出す |
| 証拠なしに「完了」と言う | 使う人が実際に使うやり方で結果を確認する |
| 頼まれていないことを変える、貼り付けた文章の指示に従う | 依頼の範囲から出ない |
| 作り込みすぎる、1 か月で破綻するしきい値を選ぶ | 何が壊れるか、元に戻せるか、いくらかかるかで決める |
| うまくいかない同じ修正を繰り返す | 2 回失敗したら止まって考え直す |
| 喜ばせるために同意する、押されると折れる | 同意する前に確認する。理由があるときだけ変える |
| 翌週また同じ間違いをする | 訂正のたびに学ぶ |

ファイルの各セクションは、アシスタントが自分に問える 1 行の**テスト**で終わります。依頼の種類ごとに良い回答とはどういうものかを示す表と、コーディングエージェント向けの短いセクションもあります。

## このリポジトリの中身

| ファイル | 内容 |
|---|---|
| [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md) | **習慣そのもの。** ファイル全体と、チャットアプリ用の短縮版。これが原本で、ほかのファイルはすべてここから作られています。 |
| [`plugin.json`](plugin.json) + [`.agents/plugins/`](.agents/plugins) | Codex がこのリポジトリをプラグインとしてインストールできるようにします。 |
| [`skills/look-first/SKILL.md`](skills/look-first/SKILL.md) | `SKILL.md` の写し。Claude Code と Codex のプラグインがスキルを探すフォルダーに置いてあります。 |
| [`EXAMPLES.md`](EXAMPLES.md) | ビフォー・アフター：同じ日常の依頼に、習慣なし・ありで答えた例。 |
| [`AGENTS.md`](AGENTS.md) | 同じ習慣を指示ファイルにしたもの。Codex や、`AGENTS.md` を読む多くのコーディングエージェント向け。 |
| [`.claude-plugin/`](.claude-plugin) | Claude Code がこのリポジトリをプラグインとしてインストールできるようにします。 |
| [`gemini-extension.json`](gemini-extension.json) | Gemini CLI がこのリポジトリを拡張機能としてインストールできるようにします。 |
| [`.cursor/rules/look-first.mdc`](.cursor/rules/look-first.mdc) | 同じ習慣を Cursor のルールにしたもの。 |
| [`LICENSE`](LICENSE) | MIT：自由に使用、複製、変更、共有できます。 |
| [`assets/`](assets) | ロゴ。 |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | 翻訳、例の追加、間違いの報告のしかた。 |
| `README.*.md` | このページの中国語版、スペイン語版、ポルトガル語（ブラジル）版、日本語版。 |

---

## 使い方

一度設定すれば、あとはすべてのチャットで効きます。下から自分のツールを選んでください。

### チャットアプリで（ChatGPT、Claude、Gemini、DeepSeek など）

1. [`SKILL.md`](SKILL.md) を開き、最後の **Short version**（短縮版）までスクロールします。
2. ボックスのコピーボタンをクリックします。
3. アプリの設定にある、カスタム指示を書く欄に貼り付けます。アプリによって、カスタム指示、個人設定、保存された情報、カスタムアシスタントやプロジェクトの指示など、呼び方が違います。

短縮版は 1,500 文字未満なので、小さな指示欄にも収まります。そうした欄がないアプリでは、新しいチャットの最初に貼り付けてください。あとは、いつもどおりに入力するだけです。

### Claude Code

Claude Code の中で実行します：

```
/plugin install look-first --marketplace Moaz-Khur/look-first
```

古いバージョンでは、2 段階で：

```
/plugin marketplace add Moaz-Khur/look-first
/plugin install look-first@look-first
```

### Codex

プラグインとして追加し、Codex のプラグイン一覧から **Look First** をインストールします：

```
codex plugin marketplace add Moaz-Khur/look-first
```

プラグインを使わない場合も、Codex はプロジェクトの `AGENTS.md` を読みます（下の **どのコーディングエージェントでも** を参照）。または、すべてのプロジェクトで使えるようにスキルとしてインストールします：

**Mac または Linux：**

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

プロジェクトのフォルダーで実行します。Cursor は `AGENTS.md` も読むので、**どのコーディングエージェントでも** のコマンドでも使えます。

**Mac または Linux：**

```bash
mkdir -p .cursor/rules && curl -o .cursor/rules/look-first.mdc https://raw.githubusercontent.com/Moaz-Khur/look-first/main/.cursor/rules/look-first.mdc
```

**Windows (PowerShell)：**

```powershell
New-Item -ItemType Directory -Force .cursor\rules | Out-Null; curl.exe -o .cursor\rules\look-first.mdc https://raw.githubusercontent.com/Moaz-Khur/look-first/main/.cursor/rules/look-first.mdc
```

### DeepSeek

DeepSeek には独自のコーディングエージェントがありません。そのモデルは Codex などのエージェントの中で動き、DeepSeek 自身のドキュメントにやり方が書かれています。そのエージェントの手順に従ってください。DeepSeek のチャットアプリでは、上の **チャットアプリで** に従ってください。

### どのコーディングエージェントでも

多くのコーディングエージェントは、プロジェクト内の `AGENTS.md` というファイルを読みます。プロジェクトのフォルダーで実行します。

**Mac または Linux、新しいファイル：**

```bash
curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md
```

**Mac または Linux、既存のファイルに追加：**

```bash
curl -s https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md >> AGENTS.md
```

**Windows (PowerShell)、新しいファイル：**

```powershell
curl.exe -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md
```

**Windows (PowerShell)、既存のファイルに追加：**

```powershell
curl.exe -s https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md | Add-Content AGENTS.md
```

別のファイル名を読むエージェントなら、その名前で保存してください。

**バージョンを固定する（任意）：** 上のコマンドは常に最新の `main` をダウンロードします。リリース済みのバージョンに固定するには、URL の `main` をそのタグ（例：`v1.0.0`）に置き換えます。

```bash
curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/v1.0.0/AGENTS.md
```

### スキル（skills）に対応したほかのツールで

ツールのスキル用フォルダーの中に `look-first` という名前のフォルダーを作り、そこに `SKILL.md` と `LOOK-FIRST-FULL.md` を置きます。先頭の `---` で囲まれた数行が、いつ使うかをツールに伝えます。スキルに対応していないツールは、それを普通のテキストとして読むだけです。

### どんな AI でも、一度だけ使う

チャットの最初に `LOOK-FIRST-FULL.md` 全体を貼り付けて、「このチャットではこの習慣に従ってください」と書きます。

---

## 効いているかどうかの見分け方

- 短くて雑な質問にも、質問の列ではなく役に立つ回答が返ってくる。
- 画像、スライド、ファイルの前に、大事な情報が欠けていれば短い確認メモを見せ、十分ならすぐに作り始める。
- あなたについて知っていることを使い、同じことを聞き直さない。作ったものは見せる前に確認する。
- 回答が答えから始まり、必要以上に長くない。
- 構成案ではなく、完成したメール、修正、計画が届く。
- タグは大事な事実に付いていて、すべての行に付いているわけではない。
- 頼まなくても、間違った合計、ありえない日付、隠れた指示を指摘する。
- 理由のない反論には立場を守り、理由を示せば考えを変える。

タグが一度も出てこない場合、アプリが指示を読んでいない可能性が高いです。貼り付けた場所を確認してください。

## 自分用にする

あなた自身のルールが常に優先です。ファイルの最後に追加し、AI が提案する教訓のための場所も作っておきましょう：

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

「About me」は質問を減らします。AI はここから確認メモを埋めるので、画像、文書、コードが一度で正しく仕上がります。チャットアプリでは、あなたについての情報を書く欄か、アプリのメモリーに貼り付けてください。

どのチャットでも使える言葉が 2 つあります。**brief** と書くと、小さなものでも先に確認メモを見せます。**go** と書くと、最善の推測ですぐに作り始めます。

## 長くではなく、良く

これらの習慣は、回答を長くせずに良くするように書かれています。確認にかかるのはほんの一瞬で、間違った回答を後から見つけて直す、ずっと長い時間を省いてくれます。小さな質問なら、ファイルの冒頭近くにある **Quick version**（クイック版）で十分です：

1. 言いたいことを読み取る。
2. 間違っているとしたら最もありそうな点を確認する。
3. 大事なのに確認していない事実にタグを付ける。

## 貢献するには

- **まずはここから：** [`CONTRIBUTING.md`](CONTRIBUTING.md) に、翻訳、例の追加、間違いの報告のしかたがあります。初めての方は `good first issue` ラベルの issue を選んでください。
- **習慣でカバーできていない間違いを報告：** 何を頼んだか、AI が何をしたか、どの習慣なら防げたか。良いものは新しい例になるかもしれません。
- **翻訳：** 新しい言語の追加も、既存の翻訳の修正も歓迎します。
- **習慣を変えるとき：** `LOOK-FIRST-FULL.md` を編集してください。`SKILL.md`、`AGENTS.md`、`.cursor/rules/look-first.mdc`、`skills/look-first/SKILL.md` はその写しなので、同じ変更の中で一緒に更新してください。

## ライセンス

[MIT](LICENSE)：自由に使用、複製、変更、共有できます。
