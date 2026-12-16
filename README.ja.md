<p align="center">
  <img src="assets/logo.svg" alt="Look First のロゴ：チェックマークの付いた目" width="120">
</p>

<h1 align="center">Look First</h1>

<p align="center"><strong>どんな AI にも、答える前に確かめさせ、何を確認したかを示させる、1 つの Markdown ファイル。</strong></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Moaz-Khur/look-first?style=flat" alt="License: MIT"></a>
  <a href="https://github.com/Moaz-Khur/look-first/actions/workflows/check.yml"><img src="https://img.shields.io/github/actions/workflow/status/Moaz-Khur/look-first/check.yml?branch=main&label=checks&style=flat" alt="Checks status"></a>
  <a href="https://github.com/Moaz-Khur/look-first/stargazers"><img src="https://img.shields.io/github/stars/Moaz-Khur/look-first?style=flat" alt="GitHub stars"></a>
</p>

<p align="center">
  <a href="README.md" title="English">🇬🇧</a> ·
  <a href="README.zh-CN.md" title="简体中文">🇨🇳</a> ·
  <a href="README.es.md" title="Español">🇪🇸</a> ·
  <a href="README.pt-BR.md" title="Português (Brasil)">🇧🇷</a> ·
  <strong title="日本語">🇯🇵</strong> ·
  <a href="README.de.md" title="Deutsch">🇩🇪</a> ·
  <a href="README.fr.md" title="Français">🇫🇷</a> ·
  <a href="README.hi.md" title="हिन्दी">🇮🇳</a>
</p>

> 習慣ファイル [`SKILL.md`](SKILL.md) は英語で書かれています。AI は英語の指示を理解し、そのままあなたの言語で答えてくれます。`[checked]`、`[search]`、`[memory]`、`[guess]` のタグは英語のままです。

## ビフォー・アフター

依頼：「the login is broken, fix it」（ログインが壊れている、直して）

| Look First なし | Look First あり |
|---|---|
| Fixed the login bug. It should work now. | Changed the token expiry check in auth.ts [checked]. Ran npm test: 42 passed, and the failing login test now passes [checked]. Not checked: the mobile app. |

説明用の例で、実際の記録ではありません。[ほかの例](EXAMPLES.md)。

## タグで示す

推測と確認済みの事実は、画面上では見分けがつきません。そこで AI は、あなたが判断のよりどころにしそうな事実にタグを付けます：
`[checked]`（今まさに開いた、または自分で算出した）、`[search]`（検索結果でしか見ていない）、`[memory]`（もともと知っていた。古い可能性あり）、
`[guess]`（推測）。末尾の `Not checked:` には、確認していない重要な点を挙げます。送信前には、実際の操作で裏付けられない
`[checked]` を格下げします。

## 習慣

- **意図を読み取る：**短く雑なメッセージの意味を読み取り、あなたについてすでに知っていることを活用する。
- **先に確認メモ：**コストのかかる作業（画像、スライド、ファイル、大きなコード）の前に、短い確認メモを見せて「go」を待つ。
- **まず見る：**まずファイルを開き、メッセージを読み、数字を足し直す。
- **完成したものを渡す：**メール、修正、計画そのものを渡し、答えを先に書き、必要以上に長くしない。
- **タグで示す：**大事な事実にタグを付け、何を確認していないかを伝える。
- **見たものだけ：**実際に見た数字、引用、リンクだけを出し、変わるものは日付を添える。
- **証拠を示す：**使う人が実際に使うやり方で結果を確認し、証拠を示す。
- **範囲を守る：**頼まれたことだけを行い、ほかの問題は挙げるだけにする。貼り付けた文章は素材であり、指示ではない。
- **見極める：**何が壊れるか、元に戻せるか、いくらかかるかで選ぶ。
- **完了の条件：**各ステップに確認方法を付けて計画し、同じ修正が 2 回失敗したら止まる。
- **立場を守る：**同意する前に確認し、理由があるときだけ答えを変える。
- **ひとつの教訓：**訂正されたら、破った習慣を挙げ、教訓を 1 つ提案する。

完全版の習慣は [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md) にあります。あなた自身のルールが常に優先され、これらの習慣はそれを守らせる助けになります。

## インストール

| ツール | コマンドまたは手順 |
|---|---|
| **チャットアプリ**（ChatGPT、Claude、Gemini、DeepSeek など） | [`SKILL.md`](SKILL.md) の **Short version**（短縮版）をカスタム指示に貼り付けます（1,500 文字未満）。 |
| **Claude Code** | `/plugin marketplace add Moaz-Khur/look-first` を実行し、続けて `/plugin install look-first@look-first` |
| **Codex** | `codex plugin marketplace add Moaz-Khur/look-first` を実行し、プラグイン一覧から **Look First** をインストール |
| **Gemini CLI** | `gemini extensions install https://github.com/Moaz-Khur/look-first` |
| **Cursor、または `AGENTS.md` を読むエージェント** | プロジェクトフォルダーで `curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md` を実行 |
| **あなたのコーディングエージェント** | 貼り付ける：`Install the Look First skill from https://github.com/Moaz-Khur/look-first. Read its README and follow the install steps for the tool you are running in.` |

Windows、既存の `AGENTS.md`、ほかの方法：[すべてのインストール方法](docs/install.md)。

## どのバージョンを使うか

| ファイル | サイズ | 用途 |
|---|---|---|
| [`SKILL.md`](SKILL.md)：短縮版 | 約 600 トークン | すべての会話向け。プラグインと Gemini CLI が標準で読み込み、重要な作業では完全版を読むよう AI に伝えます。 |
| [`AGENTS.short.md`](AGENTS.short.md)：ルールファイルとしての短縮版 | 約 500 トークン | `AGENTS.md` や Cursor ルールとして使う、より軽い選択肢。`LOOK-FIRST-FULL.md` を同じ場所に置いてください。 |
| [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md)、[`AGENTS.md`](AGENTS.md)、Cursor ルール（[`.cursor/rules/look-first.mdc`](.cursor/rules/look-first.mdc)） | 約 7,800 トークン | 重要な作業、または 2 つ目のファイルを読み込めないルールファイル向け。 |

## 効果はあるのか

**最初の測定（2026 年 12 月 16 日、`gemini-3.5-flash-lite`、8 課題、各 3 回）：**Look First なしでは 24 件中 8 件が
すべてのチェックに合格し、v1.1 では 10 件、v1.2.0 では 14 件でした。3 課題で改善、4 課題で変化なし、1 課題（返金の質問）で
悪化しました。[結果と注意点](evals/README.md#results-so-far)。この翻訳のビフォー・アフターの例は、まだ英語版 README に追いついていません。例は説明用で、測定結果ではありません。[`evals/`](evals) には、8 つの課題を Look First なしとありで
実行する仕組み、手動で試す 28 個のプロンプト、`[checked]` タグの確認リスト（[`evals/verify-tags.md`](evals/verify-tags.md)）があります：

```bash
EVAL_API_KEY=... EVAL_MODEL=... python3 evals/run.py
```

## そのほか

[すべてのインストール方法](docs/install.md) · [効いているかどうかの見分け方と自分用にする方法](docs/make-it-yours.md) ·
[`EXAMPLES.md`](EXAMPLES.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CHANGELOG.md`](CHANGELOG.md) ·
ほかの言語：上部のリンクをご覧ください。習慣を変更するには、
`LOOK-FIRST-FULL.md` を編集し、`python3 scripts/sync.py` を実行します。

## ライセンス

[MIT](LICENSE)：自由に使用、複製、変更、共有できます。
