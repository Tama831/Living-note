# セットアップ — 自走させる人向け

> 🇬🇧 English: [setup.md](setup.md)

> 物理要件・スケジュールの実態・織り手 LLM の選択肢と課金形態 (実測つき) は
> [operations.ja.md](operations.ja.md) にまとめてあります。

## 必要なもの

- Python 3.10+ (依存ライブラリなし・標準ライブラリのみ)。Linux は大抵入っています。macOS は Command Line Tools の python が 3.9 なので、新しいものを入れます (`brew install python`)。`python3 --version` で確かめる
- 織り (AI によるノートの編み直し) を自動化するなら: LLM CLI
  - 既定は [Claude Code](https://claude.com/claude-code) の `claude` コマンド
  - `config` の `"weave_command"` で任意の CLI に差し替え可 (例: `["gemini", "-p"]`)。道具なしで動く囲いは
    **既定の織り手だけ**の話です — 自分の `weave_command` を使うときは、その CLI の側で道具・MCP を切り、
    長い問いには `"weave_stdin": true` を使ってください (Linux は1引数 128KB まで)
  - **無くても動きます** — `--no-weave` で収集だけ回し、織りは手動で (後述)
- 全文取得を使うなら: `pdftotext` (macOS: `brew install poppler` / Ubuntu: `sudo apt install poppler-utils`)

## 初期設定

```bash
cp config/living-notes.example.json config/living-notes.json
cp notes/template.ja.md notes/my-topic.md   # slug と合わせたファイル名に (英語ノートなら notes/template.md)
```

`config/living-notes.json` を編集:

| キー | 意味 |
|---|---|
| `topics[].slug` | トピックの識別子 (英小文字ハイフン)。例 `my-topic` |
| `topics[].title` | トピックの表示名。織りの問いに使う |
| `topics[].queries` | PubMed 検索式。`[Title]` や `systematic[sb]` などのタグが使える |
| `topics[].note` | ノートのパス (リポジトリ相対) |
| `interval_days` | 実行間隔ゲート (既定7日 — 毎日呼んでも週1回しか動かない) |
| `initial_lookback_days` | 初回にさかのぼる日数 (既定180日) |
| `max_per_run` | 1回の取り込み上限 (既定 25)。あふれた分は消えず次回に回る |
| `dedupe_sources` | 手持ち文献リスト (.bib / .jsonl) のパス。Paperpile/Zotero の export を置くと既読論文を取り込まない + 蔵書モードの供給源になる |
| `topics[].mode` | `latest` (既定・PubMed新着) / `library` (蔵書該当分のみ) / `both` (融合)。README「自分の文献管理ツールとつなぐ」参照 |
| `topics[].library_query` | 蔵書モードで拾う条件 (正規表現、タイトル+keywords に当たる)。英語文献には英語で |
| `topics[].lang` | `ja` (既定) / `en` — 英語のノートなら `"en"` と書く。 英語は既定の `notes/template.md`、日本語雛形は `notes/template.ja.md`、織りとログ見出しが英語になる |
| `library_sources` | 蔵書モードの供給源を dedupe と分けたい時だけ指定 (省略時は dedupe_sources を使う) |
| `weave_command` | 織り手 LLM CLI。例 `["gemini", "-p"]` — 問いは最後の引数として足される (省略時は道具なしの `claude -p`・問いは標準入力) |
| `weave_stdin` | `true` なら `weave_command` に問いを標準入力で渡す (長い問い向け・既定 `false`) |
| `weave_timeout` | 織りを打ち切って次の日に回すまでの秒数 (既定 1800) |
| `weave_model` | 既定の `claude` に `--model` として渡すモデル名 (省略時は CLI の既定)。トピックに `weave_model` を書けば、そちらが優先される |
| `max_weave_entries` | 1回の織りで織る論文の本数・古い ⏳ から。残りは次の日に (既定 50・`0` は全部) |
| `search_cap` | 1回の実行で検索式1本あたりに読む PubMed の結果の上限 (既定 1000)。超えたら警告が出る — 検索式を絞るか上限を上げる |

環境変数 (任意): `NCBI_EMAIL` と `NCBI_API_KEY` があれば PubMed E-utilities に送ります (NCBI は
たくさん使う人に名乗るよう求めています。API キーがあると回数の上限も上がります)。
`tool=living-note` は常に送ります。

## 動かす

```bash
python3 scripts/living_notes_update.py --dry-run --force   # 何が取れるか素振り
python3 scripts/living_notes_update.py --force             # 初回実行 (収集+織り)
python3 scripts/living_notes_update.py --status            # 状態確認
```

### 織りを手動でやる (LLM CLI が無い場合)

```bash
python3 scripts/living_notes_update.py --topic my-topic --force --no-weave   # 収集のみ
python3 scripts/living_notes_update.py --print-weave-prompt my-topic > prompt.txt   # 問いをファイルに保存
# prompt.txt を ChatGPT / Claude / Gemini に貼り、返事を reply.md に保存
python3 scripts/living_notes_update.py --apply-weave my-topic reply.md   # - なら標準入力
```

返事は、問いの指示どおりの3つの節だけです。`--apply-weave` がそれを差し込み、⏳ を ✅ に変え、自動の織りと
同じ検査を通します。通らなかった返事は何も変えません。

### 止める・再開する

```bash
python3 scripts/living_notes_update.py --sleep my-topic   # 🛏️ 収集停止 (ノートは残る)
python3 scripts/living_notes_update.py --wake my-topic    # 🟢 再開
```

## 定期実行

スクリプトが自分で7日ゲートを持つので、**毎日1回呼ぶだけ**で週次運用になります。

cron と launchd は、対話シェルの `PATH` と環境変数 (`UNPAYWALL_EMAIL`・`NCBI_EMAIL`・`NCBI_API_KEY`) を
**引き継ぎません** — 要るものはジョブの側に書きます。既定の `claude` の織り手は絶対パス
(`~/.local/bin`・`/opt/homebrew/bin`・`/usr/local/bin`) でも探しますが、`pdftotext` と自分の
`weave_command` は `PATH` が要ります。

**Linux (cron)**:
```
PATH=/usr/local/bin:/usr/bin:/bin
# NCBI_EMAIL=you@example.com
30 21 * * * cd /path/to/Living-note && python3 scripts/living_notes_update.py >> ~/living-note.log 2>&1
```

**macOS (launchd)** — `~/Library/LaunchAgents/com.example.living-note.plist`:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>com.example.living-note</string>
  <key>ProgramArguments</key><array>
    <!-- `which python3` で確かめた絶対パス (3.10 以上。/usr/bin/python3 は 3.9 のことがある) -->
    <string>/opt/homebrew/bin/python3</string>
    <string>/path/to/Living-note/scripts/living_notes_update.py</string>
  </array>
  <key>WorkingDirectory</key><string>/path/to/Living-note</string>
  <key>EnvironmentVariables</key><dict>
    <key>PATH</key><string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin</string>
    <!-- 任意: <key>NCBI_EMAIL</key><string>you@example.com</string> -->
  </dict>
  <key>StartCalendarInterval</key>
  <dict><key>Hour</key><integer>21</integer><key>Minute</key><integer>30</integer></dict>
  <key>StandardOutPath</key><string>/tmp/living-note.log</string>
  <key>StandardErrorPath</key><string>/tmp/living-note.log</string>
</dict></plist>
```
```bash
launchctl load ~/Library/LaunchAgents/com.example.living-note.plist
```

## 全文レイヤー (任意)

ノートの文献リストから、**合法なオープンアクセス版だけ**を取得してテキスト化します。
ペイウォールの迂回はしません。

```bash
export UNPAYWALL_EMAIL=you@example.com   # Unpaywall API の利用者識別 (登録・認証不要)
python3 scripts/fulltext_fetch.py --note notes/my-topic.md
```

取得物は `data/fulltext/` に貯まり (**git 追跡外** — 著作権物を公開リポジトリに
push しないため)、grep や AI セッションでの「本文からの解答」に使えます。
オープンアクセスで取得できる割合は、分野で大きく違います。

## テスト

```bash
python3 -m pytest tests/ -q   # ネットワーク不要
```

pytest だけは標準ライブラリ外です (パイプライン本体には不要):
仮想環境の中で `python3 -m pip install pytest`、または `brew install pytest` (macOS) /
`sudo apt install python3-pytest` (Debian・Ubuntu)

## 検証メモ (2026-08-07・v0.1)

これは v0.1 の時点の検証です。v0.2 で通したもの・通していないものは [README](../README.ja.md) の
「検証済み環境」を見てください。

まっさらの Debian 12 LXC で本書の手順を上から通し検証済み: apt での前提インストール →
clone → テスト → 素振り → `--no-weave` 収集 → cron 登録 (実発火まで確認) →
`weave_command` 差し替え。織り手は claude (既定) と Gemini ラッパーの両方で実証。
LLM が無い環境では織りが保留 (⏳) のまま収集だけ進む fail-soft も実測済み。
