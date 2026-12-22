---
topic: 虫垂炎 / appendicitis
slug: appendicitis
updated: 2026-12-23
---

# 🌱 生きたノート: 虫垂炎 (ライブミラー)

> **これは作者の実稼働インスタンスのライブミラーです** — 本家で週1回の自動収集
> (PubMed) と織り直しが走るたび、このノートと鼓動 ([heartbeat](../data/heartbeat.json))
> がここに push されます。**最終チェック: 2026-12-23 JST — ノート更新あり。**
> **内容は AI が論文から編んだ要約であり、鵜呑みにしないでください。** 臨床判断は必ず
> 原著と主治医・現場の判断に従ってください。各記述の出典リンクから原文に当たれます。
> ⏳ = 収集済み・織り待ち / ✅ = 本文に編み込み済み。
> 🇬🇧 English (live translated mirror): [example-appendicitis.md](example-appendicitis.md)

## 📌 5行サマリ
<!-- LN:SUMMARY:START -->
- 虫垂炎は外科的急腹症で最も多い。生涯リスク6-9%、ピーク10-19歳。病態は「栄養-マイクロバイオーム-遺伝軸」で捉えられ、非複雑性と複雑性はサイトカイン像が異なる「二つの病気」かもしれない (Ryoo / Han 2026)。微生物は培養菌 (小児複雑性で大腸菌最多・確実性低, Almeida-Gomes 2026)・細菌叢・ウイルスの三層で語られるが、**ウイルス関与も自然軽快の機序も仮説止まり** (Berikkhanov 2026)
- 診断は「**一つの検査で決めない・一時点で決めない**」へ収束: Alvarado は単独使用不可、連続型 pARC > 固定加点式、早期の曖昧例は**観察して測り直す** (単発 AAS の AUROC 0.629 → ∆AAS 0.932)。**スコアは集団を越えて持ち運べない** (妊婦の AIR は AUC 0.752, Tavakoli 2026)。逆向きの落とし穴として、**切ったあとも熱と腹痛が続くなら診断を開き直す** (Behçet 病, Shi 2026)
- 画像は院内 CT 最強。妊婦は**超音波が先・MRI が次** (MRI 感度0.95/特異度0.97・陰性 MRI の見落とし報告なし, Habiro Alves / Khalaji 2026)。POCUS は rule-in 専用。AI/ML の高い AUC は**「臨床準備度より方法論の脆さ」の表れ** — 較正・外部検証・臨床有用性の報告が欠ける (Bašković & Pogorelić 2026)。土俵は精度競争から一次医療での振り分けへ (Hogervorst 2026, NCT06762275)
- 非穿孔性の手術 vs 抗菌薬は shared decision-making だが、**時間軸で像が変わる** — 2年超で NOM 失敗38.9%・コスト優位は長期でも保たれ (Kahana 2026)、北欧の社会レベル試算でも手術室時間と費用の節約になる (Suominen 2026, シナリオ上の数字)。小児8 RCT でも1年の手術回避は62.5-70.0%で、**確実な根治は手術側** (Hamodat 2026)。ERAT は技術成功>95%でも再発が多く**まだ研究段階** (Rehné Jensen 2026)。腹腔鏡は小児でも創部感染・腸閉塞・再手術・在院で開腹に勝り、**腹腔内膿瘍は同等** (Bardisi 2026, 大半は観察研究)
- 周術期は「抗菌薬で時間を稼いで24時間以内に切る」・**非複雑性の術後抗菌薬は不要へ** (Feltracco 2026)。複雑性は**個別化 step-up**、術後は**3日経口が静注に非劣性** (膿瘍 6.8% vs 4.9%・在院 -41時間・再入院 +4.7%, Abdirahman Mohamud 2026)。interval appendectomy の判断軸は年齢連動の腫瘍リスクへ (**40歳以上 15.2% vs 未満 2.1%**, Wu 2026)
<!-- LN:SUMMARY:END -->

## 🧵 横断まとめ
<!-- LN:SYNTHESIS:START -->
### 診断
右下腹部痛の診断精度を網羅した AHRQ 系統的レビュー (Dahabreh 2015, 1000超の研究) の結論
**「症候・身体所見・血液検査は単独では力不足、確定は画像」**は今も骨格。CT は感度
0.96-1.0・特異度 0.91-1.0 と全対象集団で最強。妊婦は MRI が代替の軸 (Danawar 2026) — この
位置づけは34研究の更新メタ解析 (Habiro Alves 2026) で**感度0.95・特異度0.97 (AUC 0.961) の
定量的裏付け**を得て、「超音波不確定例に続く第二選択の標準」として推奨されるに至った。
2020-2025年の研究に絞って読み直した系統的レビュー (Khalaji 2026, 12研究・妊婦1610例・QUADAS-2 評価)
も同じ像を返す — 感度はおおむね80-100%、特異度は多くが90%超で、**陰性 MRI が後に見落としと
判明した例を報告した研究は一つもなかった**。著者らは**「超音波が先・MRI が次」** (超音波が診断に
至らないか、臨床的な疑いと食い違うときに MRI) の経路を支持し、**MRI を第一選択とする根拠はない**
とも明言する。ただし量的統合はしておらず、撮像プロトコル・診断基準の異質性と、妊娠週数別の解析の
欠如は残る。
「US は術者依存」という指摘は POCUS 時代に定量化された: 救急医による POCUS は感度0.78・
特異度0.89 で、**陽性なら rule-in に使えるが陰性では除外できず**、fellowship 訓練の有無で
精度が変わる (Kamal 2026, 15研究メタ解析)。

臨床スコアの位置づけも「補助」から**「単独使用禁・段階的マルチモーダルの一部品」**へ明確化された。
小児で Alvarado と代替ツールを突き合わせたレビュー (Tchouala Tchakoute 2026, 2016-2026年の文献)
によれば、Alvarado は感度は良いが**カットオフ≥7で特異度57-76%**にとどまり単独では使えない。
小児特化スコアでは **PAS が感度で、AIR が特異度で勝り、AIR は壊疽・蜂窩織炎・穿孔といった
複雑性の判別にも強い**。さらに**固定加点式より連続型リスクモデル (pARC) が小児コホートで上回る**
— スコアを「点数の足し算」から「確率の推定」へ移す方向である。ここに CRP・好中球/リンパ球比 (NLR)・
選択的超音波を重ね、CT は不確定例に限って投入するのが最適解、というのがこのレビューの結論である。

ただし**スコアの性能は集団を越えて持ち運べない**。小児で特異度の強さが評価された AIR を妊婦に
当てた初の診断精度メタ解析 (Tavakoli 2026, 5研究・二変量ランダム効果モデル) では、**統合感度
66.7% (95%CI 44.2-83.5)・特異度 75.5% (40.0-93.5)・AUC 0.752** と中等度にとどまり、偽陽性率は
24.5% に及ぶ。異質性は大きく (I² 75.6%)、その源の一つが**カットオフの選び方**で、カットオフは
特異度を有意に動かすが感度は動かさない — 同一研究内でもカットオフを ≥4 から ≥9 へ上げると、感度は
99.1%→36.8% に落ち、特異度は 42.4%→97.0% に上がる。妊娠に伴う白血球・CRP の生理的変化を思えば
炎症反応ベースのスコアが揺れるのは自然で、著者らも**単独診断ではなく臨床評価の補助**と結論し、
妊婦専用のカットオフを前向き多施設研究で定めるよう求めている。妊婦では「スコアで絞って MRI で
決める」という前段の構図が、数字の上でも裏打ちされた形である (その後段の「US が先・MRI が次」は
Khalaji 2026 が再確認)。ただし 5研究と少なく、信頼区間も広い。

2026-09 の新着は、この脱・スコア単独の流れに**「時間」という次元**を加えた。成人の早期・判断困難例
(early equivocal) だけを集めた DIAMOND trial 観察群の二次解析 (Lastunen 2026, 83例) によれば、
**受診時点の Adult Appendicitis Score (AAS) 単発の AUROC は 0.629 (95%CI 0.498-0.760) と
ほとんど使いものにならない**のに対し、短時間の経過観察後に付け直した**最終 AAS は 0.936
(0.886-0.987)、観察中のスコア変化量 ∆AAS は 0.932 (0.868-0.996)** へ一気に跳ね上がる (∆CRP は
0.796 と中間)。抄録の示す閾値 (低 ≤ -2 / 中 -1〜0 / 高 ≥ 1) で切ると、**低確率群の陰性的中率 97%・
高確率群の陽性的中率 94%**。つまり早期の曖昧な腹痛では、検査を足すより**「もう一度測って差を見る」**
ほうが効く場面がある — そしてそれは同時に、早期 CT による**過剰診断と被曝を減らす**戦略でもある。
ただし n=83 の単一試験二次解析であり、閾値は同じデータ上の ROC から引かれていて (外部検証なし)、
最適な観察時間も示されていない。スコアを「点数の足し算」→「確率の推定」→「**時間の関数**」へ
移すこの二段の移動は、後述の一次医療戦略が掲げる「一つの検査で決めない」と同じ設計思想の別の顔である。

バイオマーカーの新戦力も揃ってきた: 小児で有望とされた IL-6 (Tan & Bo 2026) は成人前向きデータでも
裏打ちされ — 48種サイトカイン解析で複雑性虫垂炎は IL-6・HGF・MCP-1 が有意に高く、IL-6 単独の
複雑性予測 AUC 0.785 (Han 2026) — AI モデル (AUC 0.85-0.96、CT 深層学習が最高精度だが後ろ向き・
単施設中心で外部検証不足、Ismayilzada 2026) も続く。この「高い AUC」そのものを疑う批判的方法論
レビューも現れた (Bašković & Pogorelić 2026)。小児虫垂炎の臨床スコア・機械学習・深層学習・大規模
言語モデルを、二値診断だけでなく**重症度層別・NOM 反応予測・画像の節制 (imaging stewardship)・
術後経過まで診療の流れ全体**で見渡し、TRIPOD+AI / PROBAST+AI の基準で吟味すると、**報告される性能は
識別能 (discrimination) に偏り、較正 (calibration)・臨床有用性・外部検証・公平性・再現性は報告が
まちまちか欠けている**。著者らは「非常に高い精度という繰り返しのパターンは、臨床準備度よりも
**方法論の脆さ**を映している」と述べ、予測研究を批判的に読むためのチェックリストを添えた。
スコアが「確率の推定」へ移るほど、問われるのは並べ替えの上手さ (AUC) より**出した確率が当たって
いるか (較正)** であり、まさにそこが空白になっている — pARC や ∆AAS の外部検証にも同じ物差しが要る。
同じ慎重さは「ウイルス前駆症状」という新しい候補変数にも向けられている: 感冒様の先行症状や
ウイルス検査陽性が虫垂炎の診断・予後に独立した情報を足すかは**未確立**で、著者らはこれを
研究変数の候補にとどめている (Berikkhanov 2026, 後述)。

ただしこの精度論は一貫して**「すでに病院・ER に到達した患者」を前提**にしてきた。2026-08 の新着は
その前段 — **一次医療の入口**に土俵を移す。オランダの一般外来を対象に、外的検証済みの7項目予測
ルール + CRP POCT + リスク別マネジメント助言を束ねた診断戦略を通常診療と比較する、ハイブリッド
type 1 (有効性 × 実装) クラスター RCT が始まった (Hogervorst 2026, NCT06762275)。4-18歳の急性腹痛
(発症7日以内) を低・中・高リスクに層別し、低リスクは safety netting、高リスクは即時紹介、
中リスクのみ CRP POCT で振り分ける (CRP <10 mg/L は safety netting、10-50 mg/L は再評価か即時紹介を
GP の臨床判断と本人・保護者の希望で選ぶ、≥50 mg/L は即時紹介)。主要評価項目が感度でも特異度でもなく
**「紹介効率」= 虫垂炎でなかった子どものうち30日間紹介されずに済んだ割合 (非虫垂炎児566例で 88%→95% を
目標)** である点が新しい — 画像精度の競争ではなく、**見落としの閾値を上げずに過剰紹介を減らせるか**という
一次医療側の問いを立てている。実装評価 (reach / adoption / implementation / maintenance) を並走させる
設計も、「精度は出たが現場に降りない」問題への先回りにあたる。結果は未報告 (プロトコル段階)。
**低リスクを safety netting に置いて時間を味方につけ、再評価で振り分ける**というこの構造は、場は
一次医療と ER で違えど、Lastunen 2026 の「観察して測り直す」と地続きである — **過剰 (紹介・画像) を
時間で削る**という同じ答え方をしている。

鑑別と落とし穴も蓄積してきた: 小児の蟯虫 (Enterobius vermicularis) が虫垂炎を模倣する
(Jaffry 2026)、特発性被嚢性腹膜硬化症 (abdominal cocoon) の誤診例 (Martzivanou 2026)、
そして**虫垂切除の既往があっても遺残虫垂炎 (stump appendicitis) は起こりうる** (Gupta 2026,
25年レビュー) — 「アッペ済み=虫垂炎否定」は成り立たない。ウイルス性疾患の文脈でも、虫垂炎
そっくりに見える別の病態 (**臨床的な表現型模倣, phenocopy**) を「ウイルスが虫垂炎を起こした」と
読み違えない区別が要る (Berikkhanov 2026)。逆向きの落とし穴 — **虫垂炎のほうが
別の病気の顔をして来る**例 — もある: 生後2日の新生児 (在胎36週・2500 g) が腹部膨満・哺乳低下・
**鮮血便**で発症し、壊死性腸炎 (NEC) が疑われる状況で、開腹して急性虫垂炎が見つかった症例報告
(Kılıç 2026)。新生児虫垂炎は極めて稀で、診断の遅れと穿孔のリスクが高い。著者らは**血便に腹部膨満・
腸閉塞/イレウス所見を伴う新生児では鑑別に入れる**よう求めている (1例報告であり頻度は語れない)。
もう一つの逆向きは、**虫垂炎の診断そのものが別の病気を覆い隠す**ことである。12歳女児が急性化膿性
虫垂炎として虫垂切除を受けたのち、術後も発熱と腹痛を繰り返し、反復する口腔潰瘍・陰部潰瘍・皮疹と
針反応 (pathergy) 陽性から **Behçet 病**と最終診断された症例報告 (Shi 2026)。消化管に病変が及ぶ
Behçet 病は腹痛・下痢・血便で虫垂炎や炎症性腸疾患と紛らわしく、小児の初期像は不完全で認識が
遅れやすい。**手術で「答えが出た」あとも症状が続くなら、診断を開き直す** — 口腔・陰部潰瘍や皮疹
といった腹部の外の所見が手がかりになる (1例報告)。

### 治療
**非穿孔性 (uncomplicated)**: 虫垂切除と抗菌薬先行の両方が選択肢で、糞石の有無を見た上での
shared decision-making が型 (Talan & Di Saverio 2021) — この骨格は不変だが、2026年の新着で
議論は三方向に深まった。(1) **小児・思春期**でも抗菌薬 vs 手術の RCT メタ解析が登場した
(Allocati 2026) が、予測区間を考慮すると結論の頑健性に疑義との指摘が付いた (Nasri & Dziri
2026)。その後の更新版メタ解析 (Hamodat 2026, PROSPERO 登録・8 RCT・1920児・RoB 2/GRADE 評価、
検索は2026年7-10月まで) は、統合できない数字は統合しないという慎重な作りで、**1年時点の比較試験
2件はどちらも手術を支持** (複合エンドポイントが異なるため非統合)、**NOM で1年時点に手術を避けられた
のは 62.5-70.0%** (3試験)、合併症は不確実 (RR 1.61, 95%CI 0.63-4.13; I² 54.9%)、在院と日常復帰には
有意差なし、と整理した。結論は「**確実な根治は手術、NOM は選ばれた子で手術を避けうるが失敗・再発の
リスクを抱える**」で、家族にこのトレードオフと統合エビデンスの限界を伝えるよう求めている。
(2) さらに一歩進んで**「抗菌薬自体が要るのか」を問う抗菌薬 vs 無投薬観察のメタ解析**
(Lin 2026) が現れ、小児の至適レジメン比較 (Kakar 2026) も続く。なぜ一部が抗菌薬なしでも
治まるのか — その生物学はまだ説明されておらず、ウイルス性だから自然に引くという筋書きも
証明されていない (Berikkhanov 2026, 後述)。(3) **費用対効果**は保存的
治療が優位 (手術は16.5-83%高コスト、Farhad 2026。長期と社会レベルの試算は後述)。患者選択・アルゴリズムの整理は narrative
review 群 (Rincon Mora / Baana / Lehovsky & Hall / 小児は Hong, いずれも2026) で進み、小児では
**内視鏡的虫垂治療 (ERAT) が手術・抗菌薬に続く第三の選択肢**として論じられ始めた (Hong 2026)。
ただし ERAT を批判的に吟味した総説 (Rehné Jensen & Penninga 2026, 対象年齢を限らない) は、選ばれた
患者での技術成功率は95%を超えるものの、**技術的に成功しても持続する臨床的成功とは限らない**とする —
再発は RCT で3年 14.5%、比較観察研究で1年 24%、腹腔鏡下虫垂切除と比べたメタ解析 (抄録では書誌が
特定できず未確認) では治療成功が低く (OR 0.15, 95%CI 0.04-0.57)、再発が多い (OR 7.68, 2.32-25.46)。
しかも**虫垂を残すので病理検査ができず、虫垂腫瘍を見逃す懸念**がある (後述の腫瘍リスク軸と衝突する)。
根拠はアジアの専門施設に偏り、専門的な内視鏡の技量・設備・処置枠も要るため、著者らは ERAT を
**確立した代替ではなく研究段階の治療**と位置づけた。
エビデンス増加が速すぎるため、分野全体を living systematic review で追う evidence map
(Kleindienst 2026) まで登場した。手術は依然第一選択の位置で腹腔鏡が標準 (Vidarsdottir 2025)。
その「標準」は小児でも数字で確かめ直された: 18歳以下で腹腔鏡下虫垂切除 (LA) と開腹虫垂切除 (OA) を
比べた系統的レビュー・メタ解析 (Bardisi 2026, PROSPERO 登録・25研究・166,755例、うち RCT 7件・
観察研究18件) では、LA で**創部感染 (OR 0.68)・腸閉塞 (OR 0.24)・再手術 (OR 0.53) が減り、在院が
1.16日短く、経口摂取再開までの時間も短縮** (MD -1.14、単位は抄録に記載なし) した一方、**手術時間・
腹腔内膿瘍・合併症全体には有意差がなかった**。腹腔鏡を選んでも膿瘍のリスクは開腹と変わらない —
裏返せば**膿瘍は術式の選択では減らない**ということでもあり、小児穿孔性で術後腹腔内膿瘍が主要合併症で
あり続ける (Borca 2026) 以上、その対策は術式ではなく後述の抗菌薬の設計の側に残る。ただし症例の大半は
観察研究由来で、重症例ほど開腹に回るといった選択バイアスを免れない。抄録には信頼区間も、目的に掲げた
疼痛・整容・費用の結果も、非複雑性/複雑性の層別も示されておらず、検索は2024年11月時点。著者らも
長期成績を確かめる多施設 RCT を求めている。
WSES 2025 ガイドラインと ACS の手引きに沿って治療史と現行標準をまとめた総説 (Štefanová & Sákra 2026)
は、治療が**保存的治療 → McBurney 切開による開腹虫垂切除 → 現在の gold standard である腹腔鏡下
虫垂切除**と移ってきた流れを確認したうえで、争点を腹腔鏡の**技術細部** — ポート選択・虫垂間膜の
処理・断端閉鎖法・創部感染と腹腔内感染を防ぐ回収バッグの使用 — に置いている。外科が始まる前の
時代は保存的治療から出発していたことを思えば、いまの抗菌薬先行の議論は、抗菌薬と画像診断を
得たうえでの**「保存」への条件つきの再訪**とも読める。その再訪にも歯止めがある: **ウイルス症状や
ウイルス検査陽性は、適応のある抗菌薬や手術を控える根拠にならない** (Berikkhanov 2026)。

そしてこの議論には**時間軸という第四の軸**が加わった。従来の RCT の多くは1年時点の非劣性を語って
きたが、**追跡2年以上の研究だけを集めたメタ解析** (Kahana 2026, 1635研究をスクリーニングして9研究・
3883例・うち3件が RCT、5件が小児、追跡中央値33.6ヶ月/最長312ヶ月) は別の像を返す:
**NOM の長期失敗率は 38.9% (95%CI 31.1-46.7)、RCT に限れば 44.4% (41.4-47.4)、NOM 後に虫垂切除へ
至った割合は 36.3% (28.9-43.7)**。つまり「1年時点で8割成功」の話は、**数年単位では『4割前後が結局
手術に行き着く』という説明に置き換わる** — SDM で患者に渡す数字そのものが変わる。小児 RCT の
1年時点の手術回避 62.5-70.0% (Hamodat 2026) も、この長期像と矛盾しない入口の数字として読める。
上記の総説 (Štefanová & Sákra 2026) も、一次抗菌薬治療を「選ばれた患者での妥当な代替」と認めつつ
**長期再発率は相当高い**と明記しており、ガイドライン準拠の総説の側でもこの数字が前提になりつつある。
一方で費用は長期でも NOM 優位が保たれ (**差 €1535, 95%CI -1892〜-1178**)、Farhad 2026 の「12ヶ月止まり」
という限界を一段延ばした。NOM 中に見つかる虫垂腫瘍は約0.3%で、後述の腫瘍リスク軸とも接続する。
ただし非 RCT 6件が混在し「失敗」の定義も研究間で揺れるため、この4割という数字は**再発の重症度・
QOL・満足度を伴わない粗い指標**である点は留意が要る。

費用の議論は、個人の数字から**社会レベルの試算**にも広がった。APPAC II (CT で確認された非穿孔性
虫垂炎を、抗菌薬先行 [無作為化例] か腹腔鏡下虫垂切除先行 [適格だが非無作為化例] で治療した試験) の
患者単位の費用データ (2018年の費用を2022年水準に更新) を使い、3年時点で抗菌薬を第一選択にする
割合を10-50%と置いたシナリオモデルを組んだ北欧の試算 (Suominen 2026) では、**1人あたり抗菌薬先行が
腹腔鏡下虫垂切除より €2198 安く**、フィンランド (人口570万) で**年間 €1.6-8.1 million・手術室時間
721-3607 時間**、北欧全体で**€7.8-39.2 million・3329-16644 時間**の節約になる。著者らは、社会レベルでは
治療費と手術室資源の大きな節約になると結論する。ただしこれは実測でなく、割合を仮定したシナリオ上の
数字である。抄録からは、抗菌薬先行の失敗・手術移行の費用がどう織り込まれたか、費用の内訳も読めない
(Kahana 2026 の長期失敗率と並べて読むとき、3年時点のモデルがそれを含むかは確かめたい点)。比較の
片側が非無作為化の適格例とも読める書き方で、選択の偏りが入りうる (抄録の記載に基づく読みで、
本文は未確認)。北欧の医療体制の外への外挿にも、抄録は触れていない。

**複雑性 (complicated)**: 穿孔・蜂窩織炎 (phlegmon)・膿瘍では**個別化した step-up 戦略** — 静注
抗菌薬と経皮的ドレナージによる保存的治療から、虫垂切除、さらには盲腸底部切除・回盲部切除まで —
が推奨される (Štefanová & Sákra 2026, WSES 2025 準拠)。小児では膿瘍合併例でも腹腔鏡は安全
(Wang 2026, 前向きコホート; 小児全体の LA vs OA 比較は上述の Bardisi 2026)。保存的治療後の
**interval appendectomy の判断軸は「再発予防」から
「年齢連動の腫瘍リスク+画像所見に基づく選択」へ移動**している (Gosavi 2026; 小児は APSA 系統的
レビュー Sulkowski 2026)。この APSA レビューには早くも letter to the editor が寄せられた
(Bašković 2026) が、抄録がなく、どの点に異を唱えたかは本文未確認である。

その「腫瘍リスク」に、成人で初めて**年齢別の数字**が付いた。複雑性虫垂炎の後に interval
appendectomy (IA) を受けた成人を集めた系統的レビュー・メタ解析 (Wu 2026, 12研究・1340例・腫瘍162件、
ランダム効果モデル・GRADE 評価) では、病理で確認された虫垂腫瘍の発見率は**統合 12.2% — ほぼ8人に
1人**で、組織型は粘液性腫瘍が最多だった。年齢別のデータを持つ3研究/サブセットでは **40歳未満 2.1% に
対し 40歳以上 15.2%** (Q = 32.53, p < 0.0001) と差は鮮明で、Gosavi 2026 の言う判断軸の移動は定量の
足場を得た。ただし分母は「IA に選ばれて病理を見た人」であり、**保存的治療を受けた全員の真の有病率
ではない** (著者自身が明記) — 腫瘍を疑われた例ほど IA に回りやすいなら、数字は上に寄る。年齢層別は
3研究のみで年齢の切り方も揃わず、著者らも**年齢による一律の推奨は控え、個別の患者選択の材料**に
とどめている。非複雑性の NOM 中に見つかる腫瘍が約0.3% (Kahana 2026) であることとの桁の違いも、
病型 (非複雑性 vs 複雑性) と母集団 (NOM 全体 vs IA 選択例) の違いとして読む必要がある。
逆に、虫垂を残す治療 — 抗菌薬による NOM や ERAT — では、この**病理による発見の機会そのものが
失われる** (Rehné Jensen 2026 が ERAT について指摘)。
この腫瘍リスクの軸は虫垂の外 — 大腸 — にも伸びる: **40歳以上では虫垂炎後の
大腸腫瘍の発見率 0.5-34.6%・リスク上昇 1.2-38.5倍**と報告される (Spota 2026, scoping review
17研究) が、全て後ろ向きでフォローアップ標準の推奨には至らず、前向き研究の枠組み提案に
とどまる。奇しくも両者とも「40歳」を境に置いており、**40歳以上の複雑性虫垂炎の保存的治療後**は、
虫垂そのもの (IA) と大腸 (内視鏡) の両方で腫瘍を探しにいく理由が重なる年齢帯になりつつある。

周術期管理では、非穿孔性壊疽性虫垂炎で単回投与抗菌薬が術後継続投与と同等の可能性
(Ozen 2026, antibiotic stewardship)、小児穿孔性の術後腹腔内膿瘍が依然主要合併症 (Borca 2026) —
術式を腹腔鏡に替えても膿瘍は減らない (Bardisi 2026) —、修正 ERAS プロトコルの RCT で在院期間短縮
(Calderón-Alvarado 2026) と、「切った後」の最適化が
進んでいる — 疼痛管理・感染予防・退院支援を担う**看護ケアの evidence-based 統合** (Stansell
2026) もこの列に加わった。小児の非複雑性に絞って手術と周術期の変遷をまとめた総説 (Feltracco &
Bence 2026) は、この最適化がどこまで来たかを一望させる: 腹腔鏡は疼痛・在院・回復・創部感染で
開腹に勝って標準となり (創部感染と在院は Bardisi 2026 の数字とも合う)、単孔式 (SILS)・内視鏡・
ロボットの変法は低侵襲と整容を伸ばすが、費用と資源が壁になる。周術期では、**抗菌薬を始めたうえで
なら診断から24時間以内の待機的虫垂切除は安全**とされ、虫垂炎は「すぐ切る緊急」から「抗菌薬で
時間を稼いで切る準緊急」へ移った。術前抗菌薬は標準のまま、**非複雑性の術後抗菌薬はもはや推奨
されず**、ERAS と外来経路で**当日退院**も可能になっている。ナラティブな章立ての総説で、個々の
主張の根拠の強さは抄録からは読めない。
術後抗菌薬の stewardship には、「要るか」(非複雑性では不要へ, Feltracco 2026)・「期間」(Ozen 2026) に
続いて**「経路」**の軸が加わった。デンマーク12病院のプラグマティックな非盲検クラスター・ランダム化
クロスオーバー非劣性試験 (Abdirahman Mohamud 2026, NCT04803422) は、腹腔鏡下虫垂切除を受けた複雑性
虫垂炎の成人1021例 (経口567・静注454) で、**3日間の経口抗菌薬が静注に対し30日腹腔内膿瘍で非劣性**で
あることを示した (ITT で 6.8% vs 4.9%、絶対差 1.9%・90%CI -0.4〜4.2、非劣性マージン5ポイント。
per-protocol でも 4.9% vs 3.0%)。経口群は**在院が 41.1時間短縮**した一方、**再入院は 4.7% 増えた**
(95%CI 0.5-8.9)。著者らは臨床的に安定した患者のルーチン選択肢として推すが、膿瘍の点推定は一貫して
経口側でやや高く、「早く帰れる代わりに戻ってくる人が少し増える」というトレードオフは、患者に渡す
説明の数字として添えておきたい。抄録からは使用薬剤も、再入院の中身 (膿瘍か他の理由か) も読み取れない。

抗菌薬を「どれだけ短く」「どの経路で」使うかの議論の手前には、「何を狙うか」という問いがある。小児複雑性虫垂炎の
起炎菌を集めた系統的レビュー (Almeida-Gomes 2026, 12年間・観察コホート23研究) によれば、**最多は
大腸菌 (Escherichia coli)** で、Streptococcus 属・Bacteroides 属・Pseudomonas 属・Enterococcus 属・
Klebsiella 属が続く。腸内細菌科と嫌気性菌を軸に、Pseudomonas・Enterococcus まで視野に入れる
経験的治療の前提を、小児複雑性に絞って並べ直した形になる。単回投与で足りるかを問う stewardship
(Ozen 2026) や、経口で足りるかを問う試験 (Abdirahman Mohamud 2026, こちらは成人)、術後膿瘍の予防
(Borca 2026) の議論もこの菌像を土台にしている。ただし著者自身が
**エビデンスの確実性は低い**とし、検体採取・微生物学的手法・アウトカム報告の異質性が大きいため、
研究間の比較も一般化も難しい。抄録からは感受性パターンも読み取れないので、レジメン選択を
直接動かす知見ではなく「狙う相手の大まかな目録」として読むのが妥当である。

### 疫学・病態
生涯リスクは 6-7% (Vidarsdottir 2025) 〜 7-9% (Kleindienst 2026) と資料間で幅があり、ピークは
10-19歳。従来から地域差・食事・社会経済状態の関与が示唆されてきたが、この食事仮説を機序に
踏み込んで**「栄養-マイクロバイオーム-遺伝軸」として定式化する総説**が登場した (Ryoo 2026) —
内腔閉塞説を置き換えるのでなく補完する病態モデル。この見取り図と響き合う形で、**非複雑性と
複雑性ではサイトカインプロファイルが明確に異なる** (複雑性で IL-6・HGF・MCP-1 上昇、Han 2026,
前向き113例) ことが示され、「複雑性は非複雑性の単なる進行形ではなく別の病気」という見方 —
非複雑性で NOM が成立する理論的土台 — を免疫学的に補強した。マイクロバイオーム軸を「どの菌が
いるか」の水準で確かめる試みも現れた (Almeida-Gomes 2026, 小児複雑性で大腸菌が優位) が、量的に
統合されたのは**培養法で患者単位の有病率を報告した研究に限られる**。培養で見えるのは「育つ菌」の
目録であって、Ryoo 2026 が描く腸内細菌叢の群集構造の変化と同じものを測っているわけではない —
病態モデルの「マイクロバイオーム」と臨床検体の「起炎菌」の間には、まだ橋が架かっていない。

細菌の手前、あるいは横にいる**ウイルス**についても、所見を読み分ける枠組みが示された。82文献の
構造化ナラティブ統合 (Berikkhanov 2026) は、虫垂炎で語られてきたウイルス所見が、①虫垂組織への
**直接感染**、②全身感染に対する**宿主反応**、③虫垂炎に見える別の病態 (**臨床的な表現型模倣**)、
④腸内**ウイルス叢 (virome)** の効果 — の四つを区別せずに解釈されてきたことを問題にする。分けて
読むと、直接のウイルス性障害が記録されているのは**まれな臨床病理学的状況に限られ**、組織研究は
アデノウイルスの直接感染が頻繁だという見方に**むしろ否定的**である。全身感染がリンパ組織の
活性化・浮腫・早期の微小血管障害を起こして虫垂炎へ至るという筋書きはもっともらしいが、
**ヒトで因果の連鎖として示されてはいない**。そして非複雑性の一部が抗菌薬なしでも治まること
(cf. Lin 2026) は臨床研究で記録されているものの、**それがウイルス性だから治った、という証拠はない**。
著者らはウイルス前駆症状を「独立した診断・予後価値が未確立の研究変数の候補」にとどめ、感染の
時系列を局所炎症と転帰に結びつける前向き研究を求めている。新しいデータを出す論文ではなく、抄録
からは検索・質評価の手順も読み取れない — 価値は**観察された所見と、競合する因果仮説とを切り分けた
見取り図**にある。起炎菌の議論と重ねると、病態の「微生物」は**培養で育つ菌・細菌叢の群集構造・
ウイルス (と virome)** の三つの層で語られ、どの層もまだ局所の炎症と時系列でつながっていない。
「自然に引く虫垂炎」は、二つの病気説 (Han 2026) が示唆する非複雑性の側の性質として輪郭を
帯びつつあるが、その生物学はなお空白である。

小児では栄養状態と穿孔リスクの
関係も検討され、**肥満・BMI 単独は穿孔を予測せず、低体重とアルブミン/プレアルブミン系指標の
ほうが複雑性と一貫して関連**する (Borca 2026, 14研究)。穿孔・膿瘍形成への進展があるため迅速な
診断が予後を分ける、という臨床的要諦は不変 — それが最も厳しく効くのが年齢の両端で、**新生児では
極めて稀なぶん想起されにくく、遅れと穿孔のリスクが高い** (Kılıç 2026)。反対側の端 — 中高年 — では、
虫垂炎が**腫瘍の入口**として現れうる (IA 例の虫垂腫瘍 40歳以上 15.2%, Wu 2026; 大腸腫瘍, Spota 2026)。
なお「急性腹痛の子どもの大半は自然軽快する良性
疾患」という一次医療側の母数 (Hogervorst 2026 が想定する通常診療の紹介効率は88%) を踏まえると、
病院集団で語られる有病率とプライマリ・ケアで見える有病率のズレそのものが、診断戦略の設計変数に
なっている。発症から受診までの時点によって所見が動く (だからこそ ∆AAS が効く, Lastunen 2026)
という事実も、「虫垂炎という一枚の疾患像」ではなく**時間の関数として動く過程**を見ている証拠である。
同じ理屈は対象集団にも当てはまり、妊娠という生理状態が炎症反応ベースのスコアの性能を変える
(Tavakoli 2026) ことは、**誰に起きたかによっても所見の読み方が変わる**ことを示している。

### 未回収の問い
- 抗菌薬先行群の**5年超**の再発率・QOL・満足度 — 2年超は Kahana 2026 が埋めた (失敗38.9%・中央値33.6ヶ月) が、
  「失敗」の定義が研究間で揺れており、再発の重症度と患者体験は依然ブラックボックス
- **抗菌薬先行の費用・資源節約の実測での確かめ** — 北欧の試算 (Suominen 2026) は10-50%という仮定の割合に基づくシナリオで、
  失敗後の手術費用の扱い・内訳、手術群が非無作為化例とも読める比較の偏り、北欧以外の医療体制への外挿が抄録からは読めない。
  Kahana 2026 の長期失敗率と同じ土俵で費用を出し直せるか
- 抗菌薬 vs 無投薬観察 (Lin 2026 が提起) の大規模 RCT — 「抗菌薬先行」の中身そのものの再検証
- **自然軽快の生物学とウイルスの位置** — 抗菌薬なしで治まる非複雑性は何が違うのか。ウイルス前駆症状・検査陽性は
  独立した診断・予後価値を持つか。感染の時系列を局所炎症と転帰に結ぶ前向き研究が要る (Berikkhanov 2026 が枠組みを提示)
- 小児 NOM 推奨の頑健性 — 予測区間問題 (Nasri & Dziri 2026) をクリアする追試。8 RCT の更新版 (Hamodat 2026) でも1年比較試験は
  2件のみで複合エンドポイントが不揃いのため統合できず、合併症は不確実。長期失敗率4割 (Kahana 2026, 9研究中5件が小児) との統合も要る
- **小児の腹腔鏡 vs 開腹の長期成績と病型別の比較** — 166,755例の大半は観察研究で RCT は7件 (Bardisi 2026)。癒着性腸閉塞・
  整容・費用の長期像、非複雑性/複雑性別の効果、膿瘍が術式で減らないなら何で減らすか (抗菌薬設計との接続)
- 連続型リスクモデル pARC の外部検証と他集団への移植 — 固定加点式より優れるという知見 (Tchouala Tchakoute 2026) が
  欧米以外・成人でも成り立つか、そして EHR に載せて実際に使えるか (成人側では AAS の反復測定が同じ空白を別経路で埋めつつある)
- **∆AAS (観察して測り直す) の外部検証** — 最適な観察時間、閾値の妥当性 (Lastunen 2026 は n=83 の単一試験二次解析で
  閾値が内部データ由来)、小児・妊婦への移植、そして「時間差分」を pARC 型の連続モデルに組み込めるか
- **妊婦専用の AIR カットオフ** — 5研究・I² 75.6% でカットオフが特異度を大きく動かす (Tavakoli 2026)。前向き多施設研究で
  妊娠週数別の閾値を定め、MRI へ進む前段の振り分けにどう組み込むか。MRI 側も撮像プロトコルの標準化と妊娠週数別の解析が要る (Khalaji 2026)
- **ERAT (内視鏡的虫垂治療) の位置づけ** — 小児で第三の選択肢として提起 (Hong 2026) されたが、対象年齢を限らない吟味では研究段階
  (Rehné Jensen 2026)。長期の無再発生存・その後の虫垂切除・腫瘍学的安全性 (病理が取れない)・費用・アジア外の医療体制での実施可能性を前向き多施設で
- **interval appendectomy 適応の年齢閾値** — IA 例の虫垂腫瘍は 40歳以上 15.2% vs 未満 2.1% (Wu 2026) と差は出たが、年齢層別は
  3研究のみ・年齢の切り方が不揃い・分母は IA 選択例に限られる。保存的治療例全体での真の有病率と、画像所見を組み合わせた層別の定量化が要る
- 40歳以上の虫垂炎後の大腸内視鏡フォロー — 適応・時期の前向き検証 (Spota 2026 が枠組みを提案)。IA の判断 (Wu 2026) と同じ年齢帯で一本化できるか
- **術後経口抗菌薬の適応境界** — 3日経口は静注に非劣性だが再入院 +4.7% (Abdirahman Mohamud 2026)。再入院の中身、
  小児・汎発性腹膜炎など重症例への外挿、「経口×短期 (単回〜3日, cf. Ozen 2026)」の組み合わせは未検証
- 糞石以外の失敗予測因子 — IL-6 (+HGF/MCP-1) 等バイオマーカー×画像×AI による術前の複雑性判別
- 起炎菌研究の標準化 — 検体採取・培養/配列解析の手法を揃えた多施設研究 (Almeida-Gomes 2026 が要請)。
  感受性データと結びつけて小児複雑性の経験的レジメンを根拠づけられるか、腸内細菌叢の変化 (Ryoo 2026)・ウイルス叢 (Berikkhanov 2026) と臨床検体の菌像をつなげられるか
- AI 診断モデルの多施設・前向き外部検証と実装 (EHR/PACS 統合) — 識別能 (AUC) だけでなく**較正・決定曲線による臨床有用性・
  公平性・再現性**を TRIPOD+AI / PROBAST+AI 準拠で報告できるか (Bašković & Pogorelić 2026 がチェックリストと研究課題を提示)。
  大規模言語モデルを診療支援に使う場合の評価の物差しも未確立
- 一次医療の予測ルール+CRP POCT が実際に過剰紹介を減らし遅延診断を増やさないか — Hogervorst 2026 (NCT06762275) の結果待ち。ゲートキーパー制のないフリーアクセス医療 (日本を含む) への外挿可能性は未検討
<!-- LN:SYNTHESIS:END -->

## 📚 文献リスト (蔵書)
<!-- LN:BIB:START -->
1. **Talan DA, Di Saverio S.** Treatment of Acute Uncomplicated Appendicitis. *N Engl J Med* 2021;385(12):1116-1123. PMID [34525287](https://pubmed.ncbi.nlm.nih.gov/34525287/) / [DOI](https://doi.org/10.1056/NEJMcp2107675) — 蔵書キー `Talan2021-hm`
2. **Dahabreh IJ, et al.** Diagnosis of Right Lower Quadrant Pain and Suspected Acute Appendicitis. AHRQ Comparative Effectiveness Review No.157, 2015. [全文 (NCBI Bookshelf)](https://www.ncbi.nlm.nih.gov/books/NBK355441/) — 蔵書キー `Dahabreh2015-cr`
3. **Vidarsdottir GM, Vidarsdottir H, Moller PH.** Appendicitis – review. *Laeknabladid* 2025;111(9):366-373. PMID [40853752](https://pubmed.ncbi.nlm.nih.gov/40853752/) / [DOI](https://doi.org/10.17992/lbl.2025.09.853) — 8/7 チーム引用インポート分
4. **Jaffry K, Tran A, Hyune MA et al.** Enterobius vermicularis as a Mimic of Acute Appendicitis: A Case Report and Updated Systematic Review. *Cureus* 2026. PMID [42559549](https://pubmed.ncbi.nlm.nih.gov/42559549/) / [DOI](https://doi.org/10.7759/cureus.112171)
5. **Kakar M, Kulibaba G, Merchant Z et al.** Comparison of Two Antibiotic Combinations for Conservative Treatment of Non-Complicated Appendicitis in Children. *Medicina (Kaunas)* 2026. PMID [42512941](https://pubmed.ncbi.nlm.nih.gov/42512941/) / [DOI](https://doi.org/10.3390/medicina62071399)
6. **Nasri S, Dziri C.** Comment to: Nonoperative Management of Uncomplicated Acute Appendicitis — "Importance of Prediction Interval". *World J Surg* 2026. PMID [42489860](https://pubmed.ncbi.nlm.nih.gov/42489860/) / [DOI](https://doi.org/10.1002/wjs.70510)
7. **Ryoo MC, Hwang DL, Roura E.** Nutritional and dietary drivers in the pathogenesis of acute appendicitis: the nutrition-microbiome-genetic axis. *Proc Nutr Soc* 2026. PMID [42396694](https://pubmed.ncbi.nlm.nih.gov/42396694/) / [DOI](https://doi.org/10.1017/S0029665126105047)
8. **Ozen C, Yalcinkaya A, Eberhard MC et al.** Antibiotic stewardship in non-perforated gangrenous appendicitis: single-dose versus postoperative therapy. *Langenbecks Arch Surg* 2026. PMID [42393469](https://pubmed.ncbi.nlm.nih.gov/42393469/) / [DOI](https://doi.org/10.1007/s00423-026-04129-9)
9. **Kleindienst D, Mohr J, Maurer K et al.** Evidence map of appendicitis — a living systematic review with meta-analyses. *Langenbecks Arch Surg* 2026. PMID [42384223](https://pubmed.ncbi.nlm.nih.gov/42384223/) / [DOI](https://doi.org/10.1007/s00423-026-04113-3)
10. **Allocati E, Gerardi C, Ceresoli M et al.** Nonoperative Management of Uncomplicated Acute Appendicitis in Children and Adolescents: Systematic Review and Meta-Analysis of RCTs. *World J Surg* 2026. PMID [42251641](https://pubmed.ncbi.nlm.nih.gov/42251641/) / [DOI](https://doi.org/10.1002/wjs.70439)
11. **Wang B, Liu M, Li Z et al.** Laparoscopic appendectomy for complicated appendicitis with periappendiceal abscess versus without abscess in children: a prospective cohort study. *Surg Endosc* 2026. PMID [42209857](https://pubmed.ncbi.nlm.nih.gov/42209857/) / [DOI](https://doi.org/10.1007/s00464-026-12891-6)
12. **Danawar NA, Almohamad MM, Alkhoms KA et al.** Assessment of Acute Appendicitis in Pregnant Women: A Systematic Review of Current Evidence. *Cureus* 2026. PMID [42170145](https://pubmed.ncbi.nlm.nih.gov/42170145/) / [DOI](https://doi.org/10.7759/cureus.107410)
13. **Gupta A.** Stump Appendicitis: A 25-Year Review of Pathophysiology, Diagnosis, and Management (2000-2025). *Cureus* 2026. PMID [42158785](https://pubmed.ncbi.nlm.nih.gov/42158785/) / [DOI](https://doi.org/10.7759/cureus.107297)
14. **Stetson A, Orlas C, Li R et al.** Corrigendum to "Surgery or no surgery for pediatric uncomplicated appendicitis?" *Surgery* 2026. PMID [42115105](https://pubmed.ncbi.nlm.nih.gov/42115105/) / [DOI](https://doi.org/10.1016/j.surg.2026.110226)
15. **Lin WT, Huang YN, Wang JH et al.** Effect of antibiotic therapy versus no antibiotics on nonoperative management outcomes in uncomplicated appendicitis: systematic review and meta-analysis. *Int J Colorectal Dis* 2026. PMID [42105101](https://pubmed.ncbi.nlm.nih.gov/42105101/) / [DOI](https://doi.org/10.1007/s00384-026-05147-1)
16. **Tan L, Bo C.** The value of interleukin-6 in predicting acute appendicitis in children and distinguishing complicated appendicitis: systematic review and meta-analysis. *Front Immunol* 2026. PMID [42079617](https://pubmed.ncbi.nlm.nih.gov/42079617/) / [DOI](https://doi.org/10.3389/fimmu.2026.1790229)
17. **Borca CI, Cindrea AC, Margan MM et al.** Post-Appendectomy Intra-Abdominal Abscess in Children with Perforated Appendicitis: A Narrative Review. *Medicina (Kaunas)* 2026. PMID [42075558](https://pubmed.ncbi.nlm.nih.gov/42075558/) / [DOI](https://doi.org/10.3390/medicina62040686)
18. **Rincon Mora SA.** Current Management of Uncomplicated Acute Appendicitis: A Narrative Review of Nonoperative and Surgical Strategies. *Cureus* 2026. PMID [42064497](https://pubmed.ncbi.nlm.nih.gov/42064497/) / [DOI](https://doi.org/10.7759/cureus.106086)
19. **Lehovsky K, Hall NJ.** Is Appendicectomy Outdated in the Management of Paediatric Appendicitis? *Br J Hosp Med (Lond)* 2026. PMID [42053000](https://pubmed.ncbi.nlm.nih.gov/42053000/) / [DOI](https://doi.org/10.31083/BJHM53108)
20. **Gosavi R, McMurrick P, Teoh W et al.** Interval Appendicectomy after Conservative Management of Complicated Appendicitis: Balancing Recurrence, Neoplasm Risk, and Surveillance Strategies. *Dig Surg* 2026. PMID [42048268](https://pubmed.ncbi.nlm.nih.gov/42048268/) / [DOI](https://doi.org/10.1159/000552093)
21. **Sulkowski JP, Huerta CT, Tashiro J et al.** Interval appendectomy practices for complicated appendicitis in children: systematic review (APSA Outcomes and Evidence-Based Practice Committee). *Pediatr Surg Int* 2026. PMID [42043565](https://pubmed.ncbi.nlm.nih.gov/42043565/) / [DOI](https://doi.org/10.1007/s00383-026-06445-z)
22. **Baana M, Singh M, Banfa M et al.** Non-operative Management of Uncomplicated Appendicitis: A Review of Indications, Safety, and Clinical Algorithms. *Cureus* 2026. PMID [41994787](https://pubmed.ncbi.nlm.nih.gov/41994787/) / [DOI](https://doi.org/10.7759/cureus.105154)
23. **Calderón-Alvarado AB, Ambriz-González G, Fuentes-Orozco C et al.** Modified ERAS protocol for pediatric complicated appendicitis: a randomized clinical trial. *Pediatr Surg Int* 2026. PMID [41984227](https://pubmed.ncbi.nlm.nih.gov/41984227/) / [DOI](https://doi.org/10.1007/s00383-026-06422-6)
24. **Borca CI, Ivan CS, Fira-Mladinescu C et al.** Nutritional Status as a Risk Factor for Appendiceal Perforation in Pediatric Acute Appendicitis: Systematic Review. *Children (Basel)* 2026. PMID [41897039](https://pubmed.ncbi.nlm.nih.gov/41897039/) / [DOI](https://doi.org/10.3390/children13030326)
25. **Martzivanou EC, Atmatzidis S, Voloudakis N et al.** Idiopathic Encapsulating Peritoneal Sclerosis Mimicking Acute Appendicitis: A Case Report and Systematic Literature Review. *Am J Case Rep* 2026. PMID [41894320](https://pubmed.ncbi.nlm.nih.gov/41894320/) / [DOI](https://doi.org/10.12659/AJCR.951103)
26. **Farhad I, Khan MA, Kler A et al.** The Cost-Effectiveness of Conservatively Managed Acute Appendicitis Versus Appendicectomy: A Systematic Review. *Surg Laparosc Endosc Percutan Tech* 2026. PMID [41880556](https://pubmed.ncbi.nlm.nih.gov/41880556/) / [DOI](https://doi.org/10.1097/SLE.0000000000001454)
27. **Ismayilzada K.** Artificial intelligence for acute appendicitis diagnosis: A systematic review of current evidence, challenges, and future directions. *Medicine (Baltimore)* 2026. PMID [41861187](https://pubmed.ncbi.nlm.nih.gov/41861187/) / [DOI](https://doi.org/10.1097/MD.0000000000048094)
28. **Kamal MM, Al Reshidi BM, Bedier HM et al.** Diagnostic Accuracy of Point-of-Care Ultrasound (POCUS) for Suspected Acute Appendicitis in Pediatric and Adult Emergency Departments: A Systematic Review and Meta-Analysis. *Cureus* 2026. PMID [41841098](https://pubmed.ncbi.nlm.nih.gov/41841098/) / [DOI](https://doi.org/10.7759/cureus.103503)
29. **Habiro Alves L, Machado GF, Martin GCC et al.** Accuracy of magnetic resonance imaging for acute appendicitis in pregnant women: an updated diagnostic systematic review and meta-analysis. *Abdom Radiol (NY)* 2026. PMID [41801387](https://pubmed.ncbi.nlm.nih.gov/41801387/) / [DOI](https://doi.org/10.1007/s00261-026-05416-1)
30. **Hong B, Zhao K, Zhu G.** Operative and non-operative management of acute appendicitis in children: a narrative review. *Pediatr Surg Int* 2026. PMID [41746383](https://pubmed.ncbi.nlm.nih.gov/41746383/) / [DOI](https://doi.org/10.1007/s00383-026-06358-x)
31. **Stansell P, Francis-Johnson P.** Appendicitis: Integrating evidence-based nursing care into clinical practice. *Nursing* 2026;56(3):29-36. PMID [41725098](https://pubmed.ncbi.nlm.nih.gov/41725098/) / [DOI](https://doi.org/10.1097/NSG.0000000000000356)
32. **Han T, Borman T, Vanhatalo S et al.** Uncomplicated and Complicated Acute Appendicitis Induce Different Cytokine Patterns. *APMIS* 2026;134(2):e70168. PMID [41711118](https://pubmed.ncbi.nlm.nih.gov/41711118/) / [DOI](https://doi.org/10.1111/apm.70168)
33. **Spota A, Englesakis M, Chadi S et al.** Acute Appendicitis as a Harbinger of Colorectal Neoplasms in Patients Aged 40 or Older: A Scoping Review. *Surg Laparosc Endosc Percutan Tech* 2026. PMID [41707661](https://pubmed.ncbi.nlm.nih.gov/41707661/) / [DOI](https://doi.org/10.1097/SLE.0000000000001451)
34. **Hogervorst EM, Venekamp RP, Knol-de Vries GE et al.** Impact of a diagnostic strategy for appendicitis in children with acute abdominal pain in primary care: study protocol for a hybrid type 1 cluster randomised controlled trial. *Diagn Progn Res* 2026;10(1). PMID [42596001](https://pubmed.ncbi.nlm.nih.gov/42596001/) / [DOI](https://doi.org/10.1186/s41512-026-00234-x) — ClinicalTrials.gov [NCT06762275](https://clinicaltrials.gov/study/NCT06762275)
35. **Tchouala Tchakoute P, Iuhas A, Nechita VI et al.** Comparison of the Alvarado Score with Alternative Diagnostic Tools in Pediatric Acute Appendicitis: A Literature Review. *Pediatr Rep* 2026;18(4):115. PMID [42646659](https://pubmed.ncbi.nlm.nih.gov/42646659/) / [DOI](https://doi.org/10.3390/pediatric18040115) — [PMC13516179](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13516179/) (無料全文)
36. **Kahana N, Boaz E, Emile SH et al.** Long-term outcomes of non-operative compared to operative management of acute uncomplicated appendicitis — a systematic review and meta-analysis. *Am J Surg* 2026;261:117203. PMID [42636733](https://pubmed.ncbi.nlm.nih.gov/42636733/) / [DOI](https://doi.org/10.1016/j.amjsurg.2026.117203)
37. **Lastunen KS, Leppäniemi AK, Mentula PJ.** Repeated scoring with the adult appendicitis score improves the sensitivity and the specificity of appendicitis diagnosis in patients with early equivocal signs of appendicitis: a secondary analysis. *Eur J Trauma Emerg Surg* 2026;52(1). PMID [42690425](https://pubmed.ncbi.nlm.nih.gov/42690425/) / [DOI](https://doi.org/10.1007/s00068-026-03326-x) — [PMC13541895](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13541895/) (無料全文)・DIAMOND trial [NCT02742402](https://clinicaltrials.gov/study/NCT02742402) の観察群二次解析
38. **Almeida-Gomes RF, Massini RB, Bronzato JD, Gomes BPFA, Garcia IGO.** Microbial profiles in pediatric complicated appendicitis: a systematic review and meta-analysis. *Eur J Clin Microbiol Infect Dis* 2026 (2026-10-08 オンライン公開). PMID [42848117](https://pubmed.ncbi.nlm.nih.gov/42848117/) / [DOI](https://doi.org/10.1007/s10096-026-05662-7)
39. **Tavakoli Y, Ghanami B, Alimohammadi A, Motaharnia A.** Diagnostic accuracy of the appendicitis inflammatory response (AIR) score for acute appendicitis during pregnancy: A systematic review and diagnostic meta-analysis. *Surg Pract Sci* 2026;27:100367. PMID [42892885](https://pubmed.ncbi.nlm.nih.gov/42892885/) / [DOI](https://doi.org/10.1016/j.sipas.2026.100367) — [PMC13675802](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13675802/) (無料全文)
40. **Štefanová H, Sákra L.** Acute appendicitis - history and current management standards. *Rozhl Chir* 2026;105(9):386-390. PMID [42885638](https://pubmed.ncbi.nlm.nih.gov/42885638/) / [DOI](https://doi.org/10.48095/ccrvch2026386)
41. **Bašković M, Pogorelić Z.** A Critical Methodological Review of Clinical Scores, Machine Learning, and Large Language Models for the Diagnosis and Management of Pediatric Appendicitis. *Healthcare (Basel)* 2026;14(19). PMID [42881708](https://pubmed.ncbi.nlm.nih.gov/42881708/) / [DOI](https://doi.org/10.3390/healthcare14193269)
42. **Kılıç S, Bozdağ Ş, Aşıcıoğlu MC, Güvenç BH.** Neonatal appendicitis with rectal bleeding: an unusual presentation. *Ir J Med Sci* 2026 (2026-10-12 オンライン公開). PMID [42862451](https://pubmed.ncbi.nlm.nih.gov/42862451/) / [DOI](https://doi.org/10.1007/s11845-026-04678-4)
43. **Bašković M, Dujić B, Vuković S.** Letter to the Editor in reference to 'Interval appendectomy practices for complicated appendicitis in children: a systematic review from the APSA Outcomes and Evidence-Based Practice Committee'. *Pediatr Surg Int* 2026;42(1). PMID [42862381](https://pubmed.ncbi.nlm.nih.gov/42862381/) / [DOI](https://doi.org/10.1007/s00383-026-06679-x) — No.21 への letter・抄録なし (論点は本文未確認)
44. **Berikkhanov Z, Resnina K, Akulov Z et al.** Viral Signals in Acute Appendicitis: Direct Tissue Infection, Systemic Triggers, and the Unresolved Biology of Spontaneous Resolution. *Diseases* 2026;14(10). PMID [42929988](https://pubmed.ncbi.nlm.nih.gov/42929988/) / [DOI](https://doi.org/10.3390/diseases14100361) — [PMC13703122](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13703122/)・82文献の構造化ナラティブ統合
45. **Abdirahman Mohamud A, Kleif J, Al-Rahimi HI et al.** Oral versus intravenous postoperative antibiotics after laparoscopic appendectomy following complicated appendicitis: an open-label cluster-randomized cluster-crossover multiperiod non-inferiority study. *Br J Surg* 2026;113(11). PMID [43021726](https://pubmed.ncbi.nlm.nih.gov/43021726/) / [DOI](https://doi.org/10.1093/bjs/znag141) — ClinicalTrials.gov [NCT04803422](https://clinicaltrials.gov/study/NCT04803422)・デンマーク12病院のプラグマティック非劣性試験
46. **Wu ZJ, Wu MB, Ye YQ, Wang B.** Appendiceal neoplasm detection after interval appendectomy for complicated appendicitis in adults: a systematic review and age-stratified meta-analysis. *Int J Colorectal Dis* 2026;41(1). PMID [43020910](https://pubmed.ncbi.nlm.nih.gov/43020910/) / [DOI](https://doi.org/10.1007/s00384-026-05218-3)
47. **Bardisi ES, Bin Saddiq BW, Morad AS et al.** Laparoscopic versus open appendectomy for appendicitis in children: a systematic review and meta-analysis. *BMC Surg* 2026;26(1):793. PMID [43064974](https://pubmed.ncbi.nlm.nih.gov/43064974/) / [DOI](https://doi.org/10.1186/s12893-026-04155-w) — [PMC13786915](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13786915/)・PROSPERO CRD42025620445・25研究 (RCT 7・観察研究18)
48. **Shi Y, Ren YF, Li YD.** Behçet's disease masked by appendicitis: a case report of a 12-year-old child. *BMC Pediatr* 2026;26(1):1281. PMID [43120452](https://pubmed.ncbi.nlm.nih.gov/43120452/) / [DOI](https://doi.org/10.1186/s12887-026-07685-7) — 症例報告+文献レビュー
49. **Rehné Jensen L, Penninga L.** Endoscopic Retrograde Appendicitis Therapy: A Narrative Review of Current Evidence and Challenges for European Implementation. *Cureus* 2026;18(10):e118796. PMID [43107299](https://pubmed.ncbi.nlm.nih.gov/43107299/) / [DOI](https://doi.org/10.7759/cureus.118796) — [PMC13816207](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13816207/)
50. **Khalaji A, Kiani P, Emami A et al.** MRI performance in diagnosing acute appendicitis during pregnancy: a systematic review of contemporary evidence. *Am J Nucl Med Mol Imaging* 2026;16(5):250-262. PMID [43101330](https://pubmed.ncbi.nlm.nih.gov/43101330/) / [DOI](https://doi.org/10.62347/PWSA7291) — [PMC13809679](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13809679/)・12研究1610例 (2020-2025年)・量的統合なし
51. **Hamodat O, Najjar S, Alnamous A et al.** Antibiotic-Based Nonoperative Management Versus Appendectomy for Uncomplicated Acute Appendicitis in Children: A Systematic Review and Meta-Analysis of Randomized Controlled Trials. *J Clin Med* 2026;15(22):8910. PMID [43090943](https://pubmed.ncbi.nlm.nih.gov/43090943/) / [DOI](https://doi.org/10.3390/jcm15228910) — [PMC13803771](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13803771/)・PROSPERO CRD420261447254・8 RCT・1920児
52. **Feltracco H, Bence CM.** Advances in appendectomy for uncomplicated appendicitis. *Semin Pediatr Surg* 2026;45:151703. PMID [43067584](https://pubmed.ncbi.nlm.nih.gov/43067584/) / [DOI](https://doi.org/10.1016/j.sempedsurg.2026.151703) — 小児の総説 (章)
53. **Suominen S, Haijanen J, Lund H, Hurme S, Kortelainen M, Salminen P.** Non-operative treatment of uncomplicated acute appendicitis: evaluation of potential cost and resource savings in the Nordic region. *Br J Surg* 2026. PMID [43204833](https://pubmed.ncbi.nlm.nih.gov/43204833/) / [DOI](https://doi.org/10.1093/bjs/znag157) — APPAC II 試験の患者単位の費用データに基づくシナリオモデル (フィンランド・北欧)

> ※ No.4-28 は 2026-08-07 第1便、No.29-33 は同日第2便、No.34 は 2026-08-14 便、No.35-36 は 2026-08-29 便、
> No.37 は 2026-09-13 便、No.38 は 2026-10-11 便、No.39-43 は 2026-10-19 便、No.44 は 2026-11-03 便、No.45-46 は 2026-11-18 便、No.47 は 2026-11-25 便、No.48-52 は 2026-12-02 便、No.53 は 2026-12-23 便の編み込み分。No.1-52 の書誌はいずれも PubMed メタデータ (get_article_metadata / efetch) と全件照合済み。No.53 は収集ログの記載どおりで、PubMed 照合は未実施。
> 収集ログ側の DOI は第1便で9件 (No.5, 10, 11, 15, 16, 17, 21, 23, 24 相当)、第2便でも2件 (No.29, 30 相当) に
> 別論文の DOI が混入していたため、本リストでは PubMed 照合値に訂正した。2026-08-14 便 (No.34)・2026-08-29 便
> (No.35-36)・2026-09-13 便 (No.37)・2026-10-11 便 (No.38)・2026-10-19 便 (No.39-43)・2026-11-03 便 (No.44)・2026-11-18 便 (No.45-46)・2026-11-25 便 (No.47)・2026-12-02 便 (No.48-52) は PMID・DOI とも収集ログと
> PubMed 照合値が一致 (No.50 の DOI は大文字小文字の表記差のみ) — **9便連続で混入なし**。混入は第1・第2便 (2026-08-07) に限られ、収集ロジックかソース側の変化で自然に解消したと
> 判断し、`living_notes_update.py` の DOI 抽出は**「修理不要・監視のみ」に格下げ済み**
> (今後も編み込み時の PubMed 照合は続け、再発したら修理に戻す)。
<!-- LN:BIB:END -->

## 🆕 新着ログ
<!-- LN:LOG:START -->

### ✅ 2026-12-23 収集分 (1件・織り込み済み)

- **Non-operative treatment of uncomplicated acute appendicitis: evaluation of potential cost and resource savings in the Nordic region.** — Suominen S, Haijanen J, Lund H et al. *Br J Surg* (2026). PMID [43204833](https://pubmed.ncbi.nlm.nih.gov/43204833/) / [DOI](https://doi.org/10.1093/bjs/znag157)
  - 結論: At a societal level, antibiotic therapy for uncomplicated acute appendicitis would result in substantial treatment cost and OR resource savings.

### ✅ 2026-12-02 収集分 (5件・編み込み済み)

- **Behçet's disease masked by appendicitis: a case report of a 12-year-old child.** — Shi Y, Ren YF, Li YD *BMC Pediatr* (2026). PMID [43120452](https://pubmed.ncbi.nlm.nih.gov/43120452/) / [DOI](https://doi.org/10.1186/s12887-026-07685-7)
  - 抄録: Chronic multisystem vasculitis, Behçet's disease (BD), is characterized by relapsing autoinflammatory episodes that may affect multiple body systems and organs. Despite their heterogeneous clinical manifestations, both clinical features and laboratory findings are frequently nonspecific. However, if…
- **Endoscopic Retrograde Appendicitis Therapy: A Narrative Review of Current Evidence and Challenges for European Implementation.** — Rehné Jensen L, Penninga L *Cureus* (2026). PMID [43107299](https://pubmed.ncbi.nlm.nih.gov/43107299/) / [DOI](https://doi.org/10.7759/cureus.118796)
  - 抄録: Endoscopic retrograde appendicitis therapy (ERAT) is a minimally invasive, appendix-preserving approach to acute uncomplicated appendicitis. This narrative review critically evaluates the ERAT technique, patient selection, clinical outcomes, and challenges associated with potential implementation in…
- **MRI performance in diagnosing acute appendicitis during pregnancy: a systematic review of contemporary evidence.** — Khalaji A, Kiani P, Emami A et al. *Am J Nucl Med Mol Imaging* (2026). PMID [43101330](https://pubmed.ncbi.nlm.nih.gov/43101330/) / [DOI](https://doi.org/10.62347/pwsa7291)
  - 抄録: Acute appendicitis in pregnancy is a common surgical emergency which presents diagnostic challenges because of the limitations of ultrasound and the potential risks of ionizing radiation with computed tomography (CT). Magnetic resonance imaging (MRI) has been shown to be a safe second-line imaging m…
- **Antibiotic-Based Nonoperative Management Versus Appendectomy for Uncomplicated Acute Appendicitis in Children: A Systematic Review and Meta-Analysis of Randomized Controlled Trials.** — Hamodat O, Najjar S, Alnamous A et al. *J Clin Med* (2026). PMID [43090943](https://pubmed.ncbi.nlm.nih.gov/43090943/) / [DOI](https://doi.org/10.3390/jcm15228910)
  - 抄録: Background/Objectives: Acute appendicitis is the leading cause of emergency abdominal surgery in children. Although appendectomy remains the standard treatment, antibiotic-based nonoperative management (NOM) is an alternative for selected patients. We performed an updated systematic review and meta-…
- **Advances in appendectomy for uncomplicated appendicitis.** — Feltracco H, Bence CM *Semin Pediatr Surg* (2026). PMID [43067584](https://pubmed.ncbi.nlm.nih.gov/43067584/) / [DOI](https://doi.org/10.1016/j.sempedsurg.2026.151703)
  - 抄録: Appendicitis is the most common surgical emergency in children and a leading cause of hospitalization among pediatric patients. Over recent decades, considerable advances have transformed both operative and perioperative management of acute uncomplicated appendicitis. This chapter highlights histori…

### ✅ 2026-11-25 収集分 (1件・編み込み済み)

- **Laparoscopic versus open appendectomy for appendicitis in children: a systematic review and meta-analysis.** — Bardisi ES, Bin Saddiq BW, Morad AS et al. *BMC Surg* (2026). PMID [43064974](https://pubmed.ncbi.nlm.nih.gov/43064974/) / [DOI](https://doi.org/10.1186/s12893-026-04155-w)
  - 抄録: Acute appendicitis is among the most common pediatric surgical emergencies worldwide. Laparoscopic appendectomy (LA) has gained wide acceptance in recent years ; however, its superiority over the traditional open appendectomy (OA) is still a topic of debate, particularly regarding postoperative outc…

### ✅ 2026-11-18 収集分 (2件・編み込み済み)

- **Oral versus intravenous postoperative antibiotics after laparoscopic appendectomy following complicated appendicitis: an open-label cluster-randomized cluster-crossover multiperiod non-inferiority study.** — Abdirahman Mohamud A, Kleif J, Al-Rahimi HI et al. *Br J Surg* (2026). PMID [43021726](https://pubmed.ncbi.nlm.nih.gov/43021726/) / [DOI](https://doi.org/10.1093/bjs/znag141)
  - 抄録: The optimal administration route and duration of postoperative antibiotics for complicated appendicitis after source control remain debated. The aim of this non-inferiority cluster-randomized trial was to compare oral versus intravenous antibiotics following laparoscopic appendectomy. In this pragma…
- **Appendiceal neoplasm detection after interval appendectomy for complicated appendicitis in adults: a systematic review and age-stratified meta-analysis.** — Wu ZJ, Wu MB, Ye YQ et al. *Int J Colorectal Dis* (2026). PMID [43020910](https://pubmed.ncbi.nlm.nih.gov/43020910/) / [DOI](https://doi.org/10.1007/s00384-026-05218-3)
  - 抄録: Non-operative management is often used for complicated appendicitis, but the role of routine interval appendectomy (IA) remains debated. This systematic review and meta-analysis estimated the IA-based detection rate of appendiceal neoplasm in adults with complicated appendicitis and assessed age-str…

### ✅ 2026-11-03 収集分 (1件・編み込み済み)

- **Viral Signals in Acute Appendicitis: Direct Tissue Infection, Systemic Triggers, and the Unresolved Biology of Spontaneous Resolution.** — Berikkhanov Z, Resnina K, Akulov Z et al. *Diseases* (2026). PMID [42929988](https://pubmed.ncbi.nlm.nih.gov/42929988/) / [DOI](https://doi.org/10.3390/diseases14100361)
  - 抄録: Acute appendicitis is readily recognised, but its initiating mechanisms remain uncertain. Viral findings are often interpreted without separating direct appendiceal infection, systemic host responses, clinical phenocopies, and virome effects. We examined the evidence for these scenarios and their po…

### ✅ 2026-10-19 収集分 (5件・編み込み済み)

- **Diagnostic accuracy of the appendicitis inflammatory response (AIR) score for acute appendicitis during pregnancy: A systematic review and diagnostic meta-analysis.** — Tavakoli Y, Ghanami B, Alimohammadi A et al. *Surg Pract Sci* (2026). PMID [42892885](https://pubmed.ncbi.nlm.nih.gov/42892885/) / [DOI](https://doi.org/10.1016/j.sipas.2026.100367)
  - 抄録: This diagnostic test accuracy meta-analysis evaluated the accuracy of the Appendicitis Inflammatory Response (AIR) score for acute appendicitis (AA) in pregnant women. Following PRISMA guidance, PubMed, Embase, Scopus, and Web of Science were searched from inception through March 2026 for studies pr…
- **Acute appendicitis - history and current management standards.** — Štefanová H, Sákra L *Rozhl Chir* (2026). PMID [42885638](https://pubmed.ncbi.nlm.nih.gov/42885638/) / [DOI](https://doi.org/10.48095/ccrvch2026386)
  - 抄録: Acute appendicitis is still the most common cause of acute abdomen requiring emergency surgical intervention. This review aims to summarize the historical evolution of therapeutic strategies and present current standard management methods for acute appendicitis based on the latest international evid…
- **A Critical Methodological Review of Clinical Scores, Machine Learning, and Large Language Models for the Diagnosis and Management of Pediatric Appendicitis.** — Bašković M, Pogorelić Z *Healthcare (Basel)* (2026). PMID [42881708](https://pubmed.ncbi.nlm.nih.gov/42881708/) / [DOI](https://doi.org/10.3390/healthcare14193269)
  - 抄録: Background/Objectives: Acute appendicitis is the most common surgical emergency of childhood, yet its diagnosis remains difficult because presentations are atypical, inflammatory markers are nonspecific, and the consequences of error run in both directions, from negative appendectomy to missed perfo…
- **Neonatal appendicitis with rectal bleeding: an unusual presentation.** — Kılıç S, Bozdağ Ş, Aşıcıoğlu MC et al. *Ir J Med Sci* (2026). PMID [42862451](https://pubmed.ncbi.nlm.nih.gov/42862451/) / [DOI](https://doi.org/10.1007/s11845-026-04678-4)
  - 抄録: Neonatal appendicitis is an exceptionally rare condition with a high risk of delayed diagnosis and perforation. Its nonspecific clinical presentation may mimic other causes of acute abdomen and gastrointestinal bleeding in newborns, particularly necrotizing enterocolitis. A 36-week, 2500-g male neon…
- **Letter to the Editor in reference to the article entitled 'Interval appendectomy practices for complicated appendicitis in children: a systematic review from the APSA Outcomes and Evidence-Based Practice Committee'.** — Bašković M, Dujić B, Vuković S *Pediatr Surg Int* (2026). PMID [42862381](https://pubmed.ncbi.nlm.nih.gov/42862381/) / [DOI](https://doi.org/10.1007/s00383-026-06679-x)

### ✅ 2026-10-11 収集分 (1件・編み込み済み)

- **Microbial profiles in pediatric complicated appendicitis: a systematic review and meta-analysis.** — Almeida-Gomes RF, Massini RB, Bronzato JD et al. *Eur J Clin Microbiol Infect Dis* (2026). PMID [42848117](https://pubmed.ncbi.nlm.nih.gov/42848117/) / [DOI](https://doi.org/10.1007/s10096-026-05662-7)
  - 抄録: Appendicitis, characterized by inflammation of the vermiform appendix, remains the leading cause of acute abdomen worldwide. Emerging evidence suggests that alterations in the intestinal microbiota may play a role in its pathogenesis. This study aimed to analyze the prevalence and microbiological pr…

### ✅ 2026-09-13 収集分 (1件・編み込み済み)

- **Repeated scoring with the adult appendicitis score improves the sensitivity and the specificity of appendicitis diagnosis in patients with early equivocal signs of appendicitis: a secondary analysis.** — Lastunen KS, Leppäniemi AK, Mentula PJ *Eur J Trauma Emerg Surg* (2026). PMID [42690425](https://pubmed.ncbi.nlm.nih.gov/42690425/) / [DOI](https://doi.org/10.1007/s00068-026-03326-x)
  - 抄録: The utilization of computed tomography in the early stage of acute appendicitis may result in overdiagnosis and unnecessarily expose patients to ionising radiation. The Adult Appendicitis Score (AAS) can be used to select patients for imaging. Observation and re-scoring in the DIAMOND trial reduced …

<!-- LN:LOG:END -->