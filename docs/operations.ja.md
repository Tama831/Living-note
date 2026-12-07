# 運用の実際

> 🇬🇧 English: [operations.md](operations.md)

README と [setup.ja.md](setup.ja.md) が教えてくれないこと — 物理的に何が必要か、いつ何が動いていて
リアルタイムに何をしておく必要があるか、そしてどの織り手 LLM なら週次運用が現実的か。
「作者の環境にだけ在った前提」の最後の層を明文化したものです。

## 1. 物理要件

収集は標準ライブラリの HTTP だけで PubMed を叩くので、**Raspberry Pi 級のマシンで十分**です。
織りをクラウド LLM CLI に任せるなら計算資源は一切不要。ローカル LLM を使うなら、そのモデルの
要件がそのまま必要です (実測例は §4)。**常時稼働は必須ではありません** — 毎日の cron/launchd の
呼び出し時刻にマシンが起きていればよく、逃した回は自然回復します (§2)。

## 2. スケジュールの実態

スケジューラはスクリプトを**毎日1回**呼びますが、内蔵の7日ゲートにより実働はトピックあたり
**週1回** — 実測で収集約30秒+織り数分 (2026-08-07 の実測: `claude -p` で4〜7分、Gemini ラッパーで
約5分) です。呼び出し時刻にマシンが寝ていればその回はスキップされ、翌日の呼び出しが拾います —
ゲートは `last_run` の日付と今日の日付を (時刻でなく暦の日で) 比べるので、壊れも取りこぼしも
せず、曜日もずれていきません。

**織りは自分の予定で再挑戦します。** ノートに ⏳ が残っていれば、毎日の呼び出しで織りを試します —
7日ゲートで収集が閉じている日も — ただしトピックごとに1日1回まで (`--force` は両方の制限を無視)。
溜まった分は古い順に、1回の織りで `max_weave_entries` 本 (既定 50) まで織るので、大きな溜まりは
数日かけて消化されます。いちばん古い ⏳ が `interval_days` の2倍より古いノートには、毎回の実行で
`⚠ [slug] N blocks awaiting weave since YYYY-MM-DD — last error: …` が出ます。`--status` には
トピックごとに `pending_blocks`・`pending_since`・`note_problems`・`last_weave_ok`・`last_weave_error`
が出ます。

**リアルタイムの義務は設計上ほぼゼロ**です。正直な全リスト:

1. **月1程度**: LLM CLI のログインが切れていないか確認 (織り手が死んでも劣化は緩やか —
   ⏳ が溜まるだけで失われはしないが、織られもしない)。織り手が止まっても、もう黙ってはいません:
   実行の出力の `⚠ … awaiting weave` の行を見てください
2. **蔵書連携を使う人のみ**: 論文を足したら .bib をたまに再 export (任意)
3. **⏳ が残り続けていたら**: 手で織って回収 (`--print-weave-prompt` → 任意の AI チャットに貼る →
   返事を保存 → `--apply-weave SLUG reply.md`)

## 3. 織り手の要件と選択肢 (2026-08 時点)

織り手 LLM に必要なのは3つ:

1. **ヘッドレス実行** — 問いを受け取り (既定の `claude` は標準入力・`weave_command` は最後の引数、
   `"weave_stdin": true` なら標準入力)、答えを stdout に出す
2. **足りる文脈** — 入力はノートの織る3節 (5行サマリ・横断まとめ・文献リスト) と、いま織る ⏳ の
   論文 (1本につき抄録全文を 4,000 字まで・`max_weave_entries` 本まで)。新着ログそのものは送りません。
   出力は3節だけ。だから問いの大きさは、ログでなく横断まとめと文献リストの大きさで決まります
3. **定額プラン枠に乗る、または無料/ローカル** — 従量課金でも週次は技術的には回るが、
   「放っておける」を心理的に成立させるのは既存サブスクの枠内か無料ローカルで動く織り手

| 織り手 | 課金形態 | ヘッドレス | 検証状態 |
|---|---|---|---|
| **Claude Code `claude -p`** (既定) | Pro・Max プランの定額枠内 | ✅ | ✅ **実証済み** (全サンプルの織り手) |
| **Gemini API ラッパー** (30行程度) | 従量 (API キー)。実測サイズ (プロンプト30-60KB+全文出力)×公表単価¹で **1織り約$0.01-0.1** | ✅ | ✅ 実証済み (2026-08-07, `gemini-flash-latest`) |
| Gemini CLI | ⚠️ 無料・AI Pro/Ultra 向け提供は **2026-06-18 終了**²、現在はエンタープライズ契約か API 従量のみ | ✅ | ❌ 未検証 |
| OpenAI Codex CLI | ChatGPT 全プランの定額枠内 (CLI は Free/Go/Plus 含む全プラン同梱、プランの利用上限を共有)³ | ✅ (`codex exec`) | ❌ 未検証 |
| **Ollama ローカル (Gemma)** | 無料・ローカル | ⚠️ 素の `ollama run` は不可、HTTP API ラッパー必須 | ⚠️ **小ノートのみ実証** (CPU 163秒)、フルサイズ未証明 — §4 参照 |

出典 (2026-08-08 確認):
¹ [Gemini API flash 系単価](https://www.aipricing.guru/google-ai-pricing/) ([別ソース](https://pricepertoken.com/pricing-page/model/google-gemini-3.5-flash))
² [Gemini CLI の提供形態変更](https://www.tembo.io/blog/gemini-cli-pricing) ([別ソース](https://nerova.ai/costs-roi/gemini-cli-pricing-explained-2026))
³ [Codex rate card (OpenAI Help)](https://help.openai.com/en/articles/20001106-codex-rate-card) ([別ソース](https://www.cloudzero.com/blog/openai-codex-pricing/))

「未検証」は文字通りの意味です — 紙の上では3要件を満たすはずですが、実際に織りを通してはいません。
上の Gemini の費用の見積もりは v0.1 (織り手がノート全文を受け取って全文を返していた頃) の実測です。
v0.2 は送る量も返す量も減りましたが、測り直してはいません。

**つまみ** (どれも任意・`config/living-notes.json`):

| キー | 既定 | 何をするか |
|---|---|---|
| `weave_timeout` | 1800 | 織りを打ち切るまでの秒数 (打ち切ったら次の日にまた試す) |
| `weave_stdin` | false | `weave_command` に問いを引数でなく標準入力で渡す — 「argument list too long」が出たらこれ (Linux は1引数 128KB まで) |
| `weave_model` | — | 既定の `claude` に `--model` として渡す |
| `max_weave_entries` | 50 | 1回の織りで織る論文の本数・古い順 (0 = 全部。最低1ブロックは必ず織る) |

既定の `claude` の織り手は `--tools "" --strict-mcp-config --disable-slash-commands
--no-session-persistence` を付け、空の一時フォルダから動かします。あなたの Claude Code の設定・
MCP サーバー・スキル・hooks が無人の織りに入り込みません。これらの旗には新しめの Claude Code が
要ります。古い CLI では、更新するか `weave_command` を設定するよう告げて失敗します。

## 4. ローカルLLM実測: Gemma

**設定**: CPU のみの Proxmox LXC (AMD Ryzen 7 6800H の8コア・RAM 7GB) 上の Ollama、モデルは
`gemma4:e4b-it-qat` (量子化 6.1GB)。**公平な入力サイズ**: 小さめのノート (2.4KB — 文献1件+短い
横断まとめ) + 抄録付き新着3件、織りプロンプト計 2.8KB。

**結果 (2026-08-08 実測)** — 2回の試行を正直に:

| 試行 | 配管 | 時間 | 検証ゲート |
|---|---|---|---|
| 1 | `ollama run` CLI 直 (stdout リダイレクト) | 292秒 | ❌ **FAIL** — stdout に「Thinking...」の思考前置きと端末制御コードが混入し、出力が frontmatter で始まらなかった。正しく棄却され、何も失われていない |
| 2 | Ollama HTTP API (`/api/generate`, `stream:false`, `think:false`) | **163秒** (出力1,509トークン) | ✅ **PASS** — アンカー8/8保存・frontmatter 正常・新着3件がサマリと横断まとめに正しく編入・⏳→✅ |

**結論**: 無料のローカル 6GB モデルでも**織れる** — ただし素の `ollama run` ではだめで、
HTTP API を叩く20行程度のラッパー (Gemini ラッパーと同型) を `weave_command` に指定する必要が
ある。**未検証で正直に不明な点**: フルサイズのノート。この実測は 2.8KB プロンプトであり、
本物のノートはずっと大きく、CPU では比例して遅くなり、小型モデルの文脈長と規律への負荷も大きい。
ローカル織りは「小さいノートで実証済み・フルスケールは未証明」として扱うこと。(この実測は v0.1 の、
織り手がノート全文を返していた頃のもの。v0.2 の3節の契約では測り直していません)

どちらに転んでも、パイプラインの fail-soft は成立します: 検査 (節の欠け・空・入力に無い PMID/DOI/
リンク・文献リストの項目の欠け・横断まとめの半分未満への縮み・HTML コメントの変更) に落ちた織りは
破棄され、収集済みの ⏳ はノートに残り、次の日の実行か手動織りが回収します。非力な
ローカル織り手で失うのは仕上がりの質だけで、データは失われません。
