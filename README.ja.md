# 🌱 Living-note — 生きたノート

![living heartbeat](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2FTama831%2FLiving-note%2Fmain%2Fdata%2Fheartbeat.json)

> 🇬🇧 English (primary) → **[README.md](README.md)**

**関心を宣言すると、論文が自分で集まり、1枚のノートが編み直され続ける。**

Living-note は、医学文献の「生きたレビュー」を個人サイズで回すための小さな道具箱です。

- 関心領域を1行の検索式で宣言する (例: 虫垂炎)
- 週1回、PubMed の新着を自動収集する (無認証 API・鍵不要・Python 標準ライブラリのみ)
- AI (織り手) が**5行サマリ・横断まとめ・文献リストを編み直す** — 追記の羅列ではなく、
  ノートが常に現在地を映す。ほかは台本がやり、織り手の返事を確かめてから差し込む
- 本文が読みたくなったら、**合法なオープンアクセス全文だけ**を取得してローカルに貯める
- ノートはただの Markdown — NotebookLM に入れれば引用付き Q&A、AI チャットに貼れば相談相手になる

> **30秒ストーリー**: 蔵書3本の虫垂炎ノートに初回実行をかけたところ、直近180日の新着30本が
> 集まり、12分後には33本構成の横断まとめに自動成長しました。POCUS の使いどころ、小児の
> 「抗菌薬は本当に要るか」論争、interval appendectomy の判断軸の移動まで編み込まれた状態で、です。

## 📓 サンプルノート

すべて実際にこのパイプラインで生成されたものです。生きた原本は日本語 (作者の作業言語) で、
2本には照合検証済みの英語スナップショットがあります。

| 日本語 (原本) | English 版 | 領域 | 更新 |
|---|---|---|---|
| [虫垂炎](notes/example-appendicitis.ja.md) | [Appendicitis](notes/example-appendicitis.md) | 救急・外科 — 診断/抗菌薬 vs 手術/小児 | 🫀 live (毎週自動・EN は日本語版の翻訳ミラー) |
| [GLP-1受容体作動薬](notes/glp1.ja.md) | — | 代謝 — いま最速で動く領域の定点観測 | 🫀 live (毎週自動) |
| [フッ化水素酸曝露](notes/hydrofluoric-acid.ja.md) | — | 救急・中毒 — HF曝露の治療とマネジメント | 🫀 live (毎週自動) |
| [ペスト](notes/plague.ja.md) | — | 感染症・公衆衛生 — いまのペスト: 疫学・診断・治療・届出 | 🫀 live (毎週自動) |
| [ペスト・歴史編](notes/plague-history.ja.md) | — | ペストのノートの添えもの — 歴史と由来 (三度のパンデミック・検疫・北里とイェルサン) | 📖 手織りの添えもの |
| [Copilot活用 (ヘルスケア)](notes/copilot-healthcare.ja.md) | — | AI・医療DX — ambient scribe の実証研究と製品・制度の定点観測 | 🫀 live (毎週自動) + 手織りハイブリッド |
| [感染性心内膜炎](notes/infective-endocarditis.ja.md) | [Infective endocarditis](notes/infective-endocarditis.md) | 感染症・循環器 — 診断基準/経口スイッチ/デバイス感染 | 凍結サンプル |
| [IgG4関連疾患](notes/igg4-related-disease.ja.md) | — | 免疫・リウマチ | 凍結サンプル |
| [脂質異常症](notes/dyslipidemia.ja.md) | — | プライマリケア・予防 | 凍結サンプル |
| [コーヒーの楽しみ方](notes/coffee.ja.md) | — | 番外編 (医学外) — 初心者〜上級者 | ☕ 手織り (依頼ベース) |
| [電子カルテ情報共有サービス](notes/ehr-sharing-service.ja.md) | — | 番外編 (制度ウォッチ) — 3文書6情報・全国展開の見通し | 🗂 手織り (節目ベース) |

**🫀 live 行の更新のしくみ (自動同期)**: 作者の実稼働インスタンスが週1回 PubMed 新着を収集して
ノートを織り直し、その結果をこのリポへ直接 push します。新着ゼロの週も鼓動 (heartbeat) commit が
打たれるので、「更新がない」と「死んでいる」が外から区別できます。commit 履歴がそのまま
「生きている証拠」、冒頭のバッジが最終チェック日。GLP-1 ノートはわざと進歩の激しい領域を
選んでいます。正直な訂正: 初期の版は PubMed の検索結果を毎回 100 件で打ち切っていたため、
このページは「初回スキャンで180日に約100本」と書いていました — それは上限の数字で、件数では
ありませんでした。2026-12-07 に同じ窓 (2026/03/01–2026/08/28) で数え直すと 380 件で、残りは
黙って落ちていました。v0.2 では
検索結果を (`search_cap` まで) ページ送りで全部読み、上限に当たったら必ず警告します。

コーヒーノートは**手織りの番外編** ☕ — PubMed 収集なし、ノートの「型」だけを趣味に転用
したもの (作者の依頼ベースで織り直し)。この形が医学以外のどんな関心にも使える、という見本です。

## ふたつの入口

### 🚪 入口1: コードを書かない人 (医療者・研究者)

ノート (.md) さえ手元にあれば、この道具は要りません。上のサンプルをダウンロードして
[NotebookLM](https://notebooklm.google.com/) にソースとして入れ、日本語で質問するだけ。
引用ジャンプ付きで答えが返り、ノートブックのリンク共有で同僚にも配れます。
→ **5分ガイド: [docs/notebooklm-guide.ja.md](docs/notebooklm-guide.ja.md)**

### 🚪 入口2: 自走させたい人

以下のクイックスタートへ。Claude Code を使っている人は、このリポジトリはそのまま
プラグインとしても働きます (`/living-note` — [skills/living-note/SKILL.md](skills/living-note/SKILL.md))。

## 🚀 クイックスタート (ゼロから再現する手順)

### 0. 必要なもの

| 項目 | 用途 | 入れ方 |
|---|---|---|
| Python 3.10+ | 収集スクリプト (追加ライブラリ不要) | Linux は大抵入っています。macOS は Command Line Tools の python が 3.9 なので、新しいものを入れます (`brew install python`)。`python3 --version` で確かめる |
| LLM CLI (任意) | 織りの自動化 | 例: [Claude Code](https://claude.com/claude-code)。**無くても動く** (手順4)。API キーで織る道もあります (下の「API キーで織る」)。選択肢と費用の実際: [docs/operations.ja.md](docs/operations.ja.md) |
| pdftotext (任意) | 全文レイヤー | macOS: `brew install poppler` / Ubuntu: `sudo apt install poppler-utils` |

### 1. 取得して、関心を宣言する

```bash
git clone https://github.com/Tama831/Living-note.git
cd Living-note
cp config/living-notes.example.json config/living-notes.json
cp notes/template.ja.md notes/my-topic.md      # 英語ノートなら notes/template.md
```

`config/living-notes.json` を開き、`topics` に自分のトピックを足します。いちばん小さい形はこうです:

```json
{
  "slug": "my-topic",
  "title": "私のトピック",
  "lang": "ja",
  "queries": ["my disease[Title] AND (systematic[sb] OR guideline[pt] OR randomized controlled trial[pt] OR review[pt])"],
  "note": "notes/my-topic.md"
}
```

`lang` の既定は `ja` なので、英語のノート (template.md から作ったもの) なら `"en"` と書きます。
example の設定にはサンプルのトピックが4つ入っていて、**設定に載っているトピックは全部収集され、
織られます** — 要らないものは消してください。検索式は PubMed の記法です — まず
`<病名>[Title] AND (systematic[sb] OR guideline[pt] OR randomized controlled trial[pt] OR review[pt])` から始めるのがおすすめ。

### 2. 素振り (何も書き込まずに確認)

```bash
python3 scripts/living_notes_update.py --dry-run --force
```

こんな出力が出れば成功です:

```
[my-topic] window 2026/02/08->2026/08/07: hits=30 new candidates=25 (25-cap overflow: 5 carried to next run)
  - 42384223 Evidence map of appendicitis - a living systematic review with meta-analyses.
  ...
```

`hits` は検索の窓の中で検索式に当たった件数、`new candidates` は今回取り込む件数
(`max_per_run`・既定 25 まで) で、残りは次の回に持ち越します。

`new candidates=0` なら検索式が狭すぎます
(→ 下の「困ったとき」)。※スクリプトの画面出力は英語です (国際公開のため)。

### 3. 初回実行

```bash
python3 scripts/living_notes_update.py --topic my-topic --force
```

(`--topic` を外すと同梱サンプル4本も更新されます — 織りは1本あたり数分かかるので、
まずは自分のトピックだけで試すのがおすすめ)

新着がノートの「🆕 新着ログ」に ⏳ 付きで入り、LLM CLI があればそのまま織りが走って
5行サマリ・横断まとめ・文献リストが書き上がります (⏳→✅)。織りに失敗しても ⏳ のまま残り、
次の日の実行でまた織りを試します。

### 4. LLM CLI が無い場合の織り (手動)

```bash
python3 scripts/living_notes_update.py --topic my-topic --force --no-weave   # 収集だけ
python3 scripts/living_notes_update.py --print-weave-prompt my-topic > prompt.txt   # 問いをファイルに保存
# prompt.txt を ChatGPT / Claude / Gemini に貼り、返事を reply.md に保存してから:
python3 scripts/living_notes_update.py --apply-weave my-topic reply.md
```

返事は、問いの指示どおりの3つの節 (5行サマリ・横断まとめ・文献リスト) だけです。`--apply-weave` がそれをノートに
差し込み、⏳ を ✅ に変え、自動の織りと同じ検査を通します — 入力に無い PMID やリンクを作った
返事、文献リストの項目を落とした返事は採用せず、ノートはそのまま残ります。
(`--apply-weave my-topic -` なら返事を標準入力から読みます)

### 5. あとは放っておく

```bash
python3 scripts/living_notes_update.py            # 毎日呼んでOK — 7日ゲートで週1回だけ動く
python3 scripts/living_notes_update.py --status   # 状態確認: ⏳ の溜まり・最後の織り・ノートの問題
python3 scripts/living_notes_update.py --sleep my-topic   # 🛏️ 休止 (ノートは残る)
python3 scripts/living_notes_update.py --wake  my-topic   # 🟢 再開
```

cron / launchd への登録例と全文レイヤーの設定は [docs/setup.ja.md](docs/setup.ja.md) に
そのまま貼れる形で置いてあります。

### 検証済み環境

**v0.2 (2026-12-07)** — この版をまっさらに clone し、クイックスタートを上から通した結果:

- **macOS** (Python 3.14・Claude Code 2.1.337) — テスト→設定なしの案内→素振り→収集＋自動の織り
  (25本・約1.5分・`weave_model: haiku`)→手で織る道 (`--print-weave-prompt` / `--apply-weave`・9本)
  →ゲート・`--status`・`--sleep` / `--wake`
- **Linux** (kernel 6.8・Python 3.12・Claude Code 2.1.334) — テスト→素振り→収集＋自動の織り (25本・既定の織り手)
- **実物の大きなノート** — 織り待ちが12ブロック溜まった 134 KB のノートで、古い50本を3分かからずに
  織り込めた (Sonnet)。新しいサマリとまとめに出てくる数値43個は、すべて抄録の中に在った
- **API の道 (`scripts/weave_api.py`)**: 素の clone で上の節の手順を通し、25本を Sonnet 5.5 で織れた (2026-12-09)
- **v0.2 では通していないもの**: cron / launchd の実発火、`weave_command` の他のラッパー (Gemini・Ollama)、
  全文レイヤーの通し (単体テストのみ)。これらは下の v0.1 の結果のまま

**v0.1 (2026-08-07)**

- **macOS (開発機)** — 全手順 + 織り (Claude Code) + 全文レイヤー
- **まっさらの Debian 12 LXC** — apt 前提→clone→テスト→素振り→収集→cron 実発火→織り手差し替えまで通し確認
- **織り手の互換性** — `claude -p` (既定) と Gemini ラッパーの両方で織り上がりを実証。検証落ち時も
  収集分は保全 (fail-soft)。ローカル Gemma の実測は [docs/operations.ja.md §4](docs/operations.ja.md)

## 🔑 API キーで織る (Claude Code を使わない道)

`claude -p` の代わりに、Anthropic の Messages API で織る道です。同梱の `scripts/weave_api.py` を
`weave_command` に差すだけで、本体のスクリプトは変わりません。(「織る」= 集めた論文から、ノートの要約・まとめ・文献リストを書く工程です。以下は macOS / Linux の書き方で、Windows では `.venv\Scripts\python.exe` のように読み替えます)

**うれしいこと**
- Claude Code の説明書きや設定を読み込まないので、**入力が問いの長さで済みます**。25本を織った実測で入力 約1.9万トークン・出力 約1万トークン (下記)。
- [Anthropic Console](https://platform.claude.com) の**前払いクレジット**で動きます。Claude のサブスクの枠は使いません。

**手順**

1. **認証** — Anthropic の CLI (`ant`) で `ant auth login` を済ませてあれば、SDK が保存済みの認証情報を探すので鍵は要らない、
   という道もあります (この道は、筆者はまだ通していません)。確実なのは、Console で作った鍵を環境変数に入れる道です:
   `export ANTHROPIC_API_KEY=...`。cron で回すなら、cron の環境にも同じ変数を渡してください (`export` はそのシェルを閉じると消えます)
2. **SDK を入れる** — この1本のスクリプトだけが公式の `anthropic` パッケージを使います
   (リポジトリの他の部分は今までどおり標準ライブラリだけです)。リポジトリの直下で:
   ```bash
   python3 -m venv .venv
   .venv/bin/pip install -r requirements-api.txt
   ```
3. **config の2行** — `config/living-notes.json` の、いちばん外側の `{ }` の直下 (トピックの中ではありません) に足します。前後のキーとの間のカンマに気を付けて:
   ```json
   {
     "interval_days": 7,
     "weave_command": [".venv/bin/python", "scripts/weave_api.py", "--model", "claude-sonnet-5-5"],
     "weave_stdin": true,
     "topics": [ ... ]
   }
   ```
   (`config/weave-api.example.json` に同じ2行があります。`claude-sonnet-5-5` は例で、2026-12-09 に動作を確かめたモデル名です)
   相対パスは、リポジトリの直下から数えます (織り手はそこから動きます)。`weave_stdin` は必須です
   (問いが長いため、引数でなく標準入力で渡します)。`--effort`・`--max-tokens` は、フラグと値を別々の要素にして
   同じ並びに足せます (例: `"--effort", "medium"`)。費用を下げたいときの `"--thinking", "off"` は、下の費用の目安を読んでから。
4. **1回試す** — `python3 scripts/living_notes_update.py --topic my-topic --force` (`my-topic` は自分のトピックの `slug` に)。
   `--force` は「収集の間隔」と「1日1回の織り」の制限を外すだけで、ノートを消したり書き直したりはしません。
   新着の ⏳ が ✅ に変われば成功です (新着が無いときは何も起きません)。

**費用の目安** (定価換算・目安です): 虫垂炎の論文25本 (抄録つき) を新しいノートに織って、
入力 19,202 トークン・出力 9,690 トークン、**約 $0.14** (Sonnet 5.5 の定価 入力 $2・出力 $10 / 100万トークンで計算・2026-12-09 の実測、1回・約1分)。
既に長いノートを織り直すときは、ノートの分だけ入力が増え、**出力も増えます** (織りは要約・まとめ・文献リストの3節を毎回まるごと書き直すため)。
約16万字のノート (GLP-1 受容体作動薬・新着4まとまり) では、入力 約8.7万・出力 約7.3万トークンで **約 $0.90** でした
(既定の設定のまま・定価 入力 $2・出力 $10 / 100万トークンで計算・2026-12-09 の実測1回)。出力には、モデルが考える分も
数えられます。以前の既定だった上限 6.4万トークンでは、この考える分も足されて切れたので、今の既定は 12.8万トークンです。
もっと安くしたいときは `"--thinking", "off"` を足すと、考えずに書くぶん同じノートで約 $0.72 になります。ただし、
まとめの節も考えずに書くので、**質が下がりうる取引**です。既定 (考える) を勧めます。`--thinking off` は既定のモデル
(Sonnet 5.5) で、`--effort` を付けないか high 以下のときに効きます (API の `thinking: {"type": "between_tools"}` を送ります。
2026-12-09 に通ることを確かめました)。ほかのモデルや xhigh・max では、警告を出して考えるまま動きます。
毎週1トピック (月4〜5回) なら、新しいノートで月に約 $0.6〜 (円では100円前後から)、長いノートでは1回 $1 前後までが目安です
(長いノートの額は上の1回の実測からの推定です)。
単価は変わるので、最新の料金表で見直してください。

**注意**
- **クレジットの種類ごとに、どの使い方に使えるかは条件が違います** (APIで使えるか、対象のモデルは何か、
  有効期限など)。手元のクレジットが API の利用に使えるかは、自分の Console の表示と条件で確かめてください。
- 織り手は問いを読んで文を返すだけで、道具は何も持ちません。ノートに入る前の検査 (入力に無い PMID・DOI・リンクを
  通さない等) は `claude -p` の道と同じです。
- 使うモデルを変えたいときは、`weave_command` の `--model` を書き換えます。この道では、トピックごとの
  `"weave_model"` は効きません (`claude -p` の既定の道だけの設定です)。

## しくみ

```
関心の宣言 (config)                     ┌── 🛏️ --sleep でいつでも停止 (ノートは残る)
   │                                    │
   ▼        7日ゲート                    │
PubMed 新着収集 ──→ 蔵書と重複判定 ──→ 新着ログに追記 (⏳)
                                                     │
                     織り手 (LLM) は3つの節と、⏳ の論文の抄録全文を受け取り、
                     3つの節だけを書き直して返す
                                                     │
                     台本が返事を検査して差し込み、⏳→✅ に変える。
                     失敗したら ⏳ のまま残り、次の日にまた試す (fail-soft)
                                                     │
                                                     ▼
                    📌 5行サマリ / 🧵 横断まとめ / 📚 文献リスト が更新される
                                                     │
        (任意) 合法OA全文 → ローカル全文ストア → 「その中から解答」
```

## 🔗 自分の文献管理ツールとつなぐ (Paperpile / Zotero)

手持ちの文献リスト (BibTeX export) を置くと、Living-note は**あなたの蔵書**とつながります。
export の作り方 — Paperpile: 論文を選択 → Export → BibTeX / Zotero: File → Export Library →
BibTeX。できた .bib を `library/my-library.bib` などに置き、config の `dedupe_sources` に登録します。

つながると、トピックごとに**3つのモード**が選べます (`"mode"`):

| mode | 何をするか |
|---|---|
| `latest` (既定) | PubMed の新着を集めて織る —「最新の知見を中心に」 |
| `library` | **自分が集めた蔵書の中だけ**から該当分を拾って織る。PubMed は見ない |
| `both` | 融合 — 蔵書を土台に、新着がその上に編み込まれていく |

```json
{
  "dedupe_sources": ["library/my-library.bib"],
  "topics": [
    {
      "slug": "appendicitis",
      "title": "虫垂炎",
      "mode": "both",
      "library_query": "appendicitis|appendix",
      "queries": ["appendicitis[Title] AND (systematic[sb] OR review[pt])"],
      "note": "notes/appendicitis.md"
    }
  ]
}
```

- `library_query` は蔵書から拾う条件 (正規表現・大文字小文字無視、タイトル+keywords に当たる)。
  英語文献には英語で書きます
- `latest` モードでも `dedupe_sources` は効きます — 蔵書済みの論文は新着として二重取り込みしない
- 蔵書由来の論文は新着ログで「from library」と表示され、区別が付きます
- 正直な注意: .bib は**手動 export** です — 論文を足したらたまに export し直してください
  (この道具はまだ手動の書き出しを読みます。文献管理ツールとのライブ同期は未対応)
- 今後の候補（約束ではありません）: Zotero には公開の Web API（読み取り・API キーで認証）と、デスクトップ版が
  PC 内で動かす同じ形のローカル API があります。これで読めるようにできれば、手動 export の手間は減らせそうです。
  .bib 経由は、どの文献管理ツールでも使える共通の入口として残します。
  Paperpile にも REST API があり、2026-12 時点では限定ベータです（利用には Paperpile 側への申請と、設定画面での API キー
  発行が要ると案内されています）。正式公開されたら、同じ形で選択肢に加えられそうです。

## 🔧 困ったとき

| 症状 | 対処 |
|---|---|
| `new candidates=0` (新規候補なし) | 検索式を広げる (`[Title]`→`[Title/Abstract]`)、または `initial_lookback_days` を 365 に — この調整は、最初の本番実行の**前に** `--dry-run --force` で。本番を1回通すと最初の検索の窓が固定されるので、やり直すなら `data/status/living-notes-state.json` のそのトピックの欄を消す (ノートにもう載っている論文は、消しても取り込み直されない) |
| ヒットが多すぎ・雑音だらけ | `[Title]` に絞る、`AND (systematic[sb] OR guideline[pt] ...)` で種別を絞る |
| ⏳ が残ったまま (織りが走らない) | LLM CLI 未検出。`--print-weave-prompt` と `--apply-weave` で手で織る、または `weave_command` に手持ちの CLI を設定。`--status` に溜まりと最後のエラーが出ます |
| `note problem — nothing written for this topic` | ノートの8つの `<!-- LN:... -->` アンカーが欠けている・重複している・順序が違う。`notes/template.ja.md` から写してください。`rename LN:REFS to LN:BIB` と出たら、そのとおり (START と END の両方) に直す |
| `⚠ [slug] N blocks awaiting weave since …` | 織りがしばらく失敗し続けています。行の最後が最後のエラー。よくある原因: LLM CLI が無い・時間切れ (`weave_timeout` を上げる)・`claude` が古い (更新する) |
| `weave LLM failed … can't respond …` (モデルが返事を断った) | モデルによっては扱わない題材があります (例: 危険な病原体)。問いを言い換えて通そうとせず、そのトピックに `"weave_model"` で別のモデルを指定するか、そのノートだけ手で織ってください (`--print-weave-prompt` + `--apply-weave`) |
| `weave rejected: IDs not in input` / `links not in input` / `BIB lost IDs` | 織り手が入力に無い PMID・DOI・リンクを作った、または文献リストの項目を落とした。何も書き込んでいません。⏳ は残り、次の日にまた試します |
| `weave paused after 3 failures — next automatic try on the next collection day` | 織りが3回続けて失敗したので、毎日の再挑戦を次の収集の日 (ふつうは週1回) まで休んでいます。`--status` に出る原因を直してから、`--force` で今すぐ試せます |
| `ANTHROPIC_API_KEY` が無い・`Could not resolve authentication` (API の道) | 鍵を環境変数に入れるか、`ant auth login` でサインインする。cron から回すなら cron の環境にも渡す |
| `credit balance is too low` (API の道) | Console の前払いクレジットの残高が足りません。入れるか、クレジットが API の利用に使える種類かを Console で確かめる。織りは ⏳ のまま残り、次の日にまた試します |
| `the model declined` (API の道・refusal) | そのモデルが扱わない題材です。`weave_command` の `--model` を別のモデルにするか、そのノートだけ手で織る。トピックごとの `"weave_model"` はこの道では効きません |
| `⚠ … query matched N papers but only the newest … are read` | 1つの窓で `search_cap` を超える論文に当たっています。検索式を絞るか `search_cap` を上げる |
| NotebookLM に .md が上がらない | 中身を Google ドキュメントに貼り、それをソース指定 (同じ効果) |
| 全文が取れない (`no_oa`) | ペイウォール内 = 正当な限界。オープンアクセスの割合は分野で大きく違う |

## 🔒 織り手にできること・できないこと

- **道具なしで動く。** 既定の織り手は `claude -p` を、道具なし・MCP サーバーなし・スラッシュコマンドなし・
  会話の記録なしで、空の一時フォルダから動かします。問いは標準入力で渡します。織り手にできるのは、
  問いを読んで文を返すことだけです。これは**既定の織り手だけ**の話です: 自分の `weave_command` を
  使うときは、その CLI の側で道具・MCP を切ってください。長い問いには `"weave_stdin": true` を
  勧めます (Linux は1引数 128KB まで)。
- **抄録はデータで、指示ではない。** 論文の題名と抄録は他人が書いた文です。不可視文字・HTML コメント・
  リンク記法を除いてから、「外から来たデータ」と印を付けた囲いの中に入れて渡します。
- **題名・抄録の HTML とリンク記法は無害化する。** ノートに入る前に、論文の文がページにリンク・画像・
  太字を仕込めないようにします。抄録に書かれた URL は、出典の一部として文字のまま残ります。
- **入力に無い ID とリンクは通さない。** 返事の中の PMID・DOI・URL のうち、ノートにも新着にも無いものが
  あれば採用しません。文献リストの項目を落とした返事、横断まとめを半分未満に縮めた返事、
  あなたが置いた `<!-- ... -->` コメントを変えた返事も同じです。
- **それでも要約は誤りうる。** この検査が止めるのは作り話の引用で、読み違いではありません。
  論文の結論を取り違えることはありえます — 頼る前にリンクから原文に当たってください。

## 設計原則

- **単一の蔵書 + ビューとしてのノート** — 情報がノートブック単位で分断されない。蔵書はひとつ、ノートは関心ごとの「窓」
- **合法 OA のみ** — 全文取得は Unpaywall 経由のオープンアクセス版だけ。ペイウォール迂回はしない
- **fail-soft** — 外部 API や LLM が落ちても、定期実行を道連れにしない。収集済みは必ず残る
- **降ろしても失われない** — `--sleep` で収集は止まるが、ノートは読み物として生き続ける
- **ただの Markdown** — ロックインなし。どの AI にも、どのエディタにも、10年後の自分にも読める

なぜこの形か (先行14ツールの比較表つき): [docs/design.ja.md](docs/design.ja.md)

## ⚠️ 医療情報についての断り

このツールが生成するノートは **AI による文献要約であり、医学的助言ではありません**。誤りが
含まれえます。臨床判断は必ず原著論文・ガイドライン・各現場の判断に基づいてください。ノートは、
主張に出典へのリンクを付ける作りになっています — 「原文に当たれること」を信頼性の根拠にしてください。

## ライセンス

MIT — 自由に使い、直し、配ってください。

作者が管理する公式の置き場は https://github.com/Tama831/Living-note で、Living-note そのものは無料です（呼び出す LLM の利用料は別です）。MIT ライセンスなので誰でも再配布・販売できますが、ほかの場所で掲載・販売されているものは、作者が出品・推薦したものではありません。
