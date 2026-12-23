# Carl Design

[中文](README.md) · [English](README.en.md) · **日本語**

```bash
npx skills add LearnPrompt/carl-design -g --skill '*' -a claude-code -a codex -y
```

ビジュアル・映像クリエイター向けの AI デザイン・監督・音声・3D Skill 集です。実制作で検証された**配色判断、ポスター修正、AI 映画とアニメの監督設計、完成映像の検収、動画の再アフレコと演技音声、3D のローポリ化とリギング、Blender 4K 三次元世界再構築と複数台高速化**を、そのまま使えるワークフローとしてまとめています。

![『街を背負う船』のフレーム：灯台の沖を、灯りのともる街を背負って進む巨大なクジラ](assets/film-pilot-hero.jpg)

## Carl Design の役割

AI によるビジュアル生成が破綻する原因の多くは、プロンプトを書く前にあります。**最初に何を見せるか**、**空間・物理・物語の論理が成立しているか**が決まっていないことです。モデルの描画力はたいてい足りています。

Carl Design はその設計層を担います：

1. **生成前に設計判断を固める**：「高級感」「映画的」といった抽象語を並べる代わりに、視線誘導、色の役割分担、カメラ意図、観察できる演技の流れを具体化します。
2. **静止画・映像・音声・3D を一貫した基準で扱う**：ポスター・ブランド・商品の配色と焦点設計は `color-logic` が担当します。映像は 5 つの監督 Skill で分担します：`ai-film-director` は監督プラン全体、`cinematic-realism` は信じられる人物・演技・映画的な視聴覚言語、`animation-director` は手描き・ストップモーション・実験アニメ、`kling-anime` は一文から Kling 用手描き短編の最初のフレームと動画プロンプトを作成、`film-review` は完成映像の審査で、どれも単独で使えます。音声は 2 つの Skill で分担します：`video-redub` はフレーム抽出から Seed Audio 1.5 の 4 層再アフレコ設計と 3 トラック分離までを担当し、`voice-acting` は Seed TTS 3.0 公式の 86 制御タグで感情曲線と非言語表現を組み込みます。3D は 2 つの Skill で分担します：`hyper3d-asset-workflow` は単体アセットのローポリ化・リギング・書き出し検収を、`blender-4k-world` は Blender によるフォトリアル 4K 三次元世界構築、3 段階レンダリング、複数台／Colab 分散処理、0 フレーム再レンダリング仕上げを担当します。
3. **実案件の検証から継続的に磨く**：実際の制作事例で確かめた手順、比較サンプル、確認ポイントを Skill 化しています。新しいプロジェクトは企画から完成まで [`cases/`](cases/README.md) に記録し、次に似た課題が出たときに参照できます。

> `carl-content-skills` との役割分担：`carl-content-skills` は企画選定・記事執筆・動画台本・編集・公開を担当し、**Carl Design はビジュアル・映像・音声設計そのもの**（配色、ポスター、アートディレクション、映画・アニメの監督設計、完成映像の審査、動画の再アフレコと演技音声、3D アセット、Blender 4K 三次元世界制作）に専念します。

## 使い方

画像・ブリーフ・企画メモを渡します。どの Skill を使うか迷ったら統合入口 `carl-design` を呼べば、素材とゴールから振り分けます。目的が決まっていれば Skill を直接呼び出します（Claude Code は `/skill-name`、Codex は `$skill-name`）：

```text
/carl-design イベントポスターと 45 秒ショートの企画があります。どこから手をつけるべきか見て。
```

```text
/ai-film-director 45秒の海洋異世界ショートフィルムを作りたい。巨大なクジラの背中に動く街がある世界で、老水先案内人がランタンを持って海辺へ出た先にクジラが浮上する構成。参照アセット、タイムライン絵コンテ、最終動画プロンプトを組んで。
```

```text
/color-logic このイベントポスター案で、中央の音波を一番最初に目立たせたい。配色を診断して、レイアウトを崩さない英語の編集プロンプトを出して。
```

```text
/cinematic-realism 狭い修理工場で二人が一本の鍵を奪い合う。二人の位置関係、演技の流れ、ショットを組んで。
```

```text
/animation-director 手描きアニメのアクションを設計して：紙の人形が風に飛ばされ、街灯につかまる。キーポーズ、変形、カメラを出して。
```

```text
/kling-anime この一文を 15 秒・16:9 の手描きアニメにして、最初のフレームと動画のプロンプトを分けて出して：犬がリードをくわえて玄関へ走るが、飼い主が手に取ったのは動物病院の診察記録だった。
```

```text
/film-review この 30 秒の完成映像を見て、演技と空間を評価し、そのまま使うか、部分修正か、再生成かを判断して。
```

```text
/hyper3d-asset-workflow このオリジナルキャラクターのデザイン画を、ゲーム用のローポリキャラクターにしたい。衣装のディテールを残し、ボーンを入れて、あとからモーションを取り込めるようにして。まず参照画像を確認し、ローポリ設定とリギング案を提案して。有料の送信前には必ず費用を確認して。
```

```text
/blender-4k-world ローカルの Blender 5.2+ で 60 秒の 4K 歴史遺跡ウォークスルー映像を再構築して。まず環境診断スクリプトでタイル幅とデノイザーの最適値を測定し、SVG カメラ経路図とクレイ試写を確認してから、ローカル機と Colab にカット単位で割り振り、仕上げは finish.py の 0 フレーム再レンダリングで音声差し替えできるようにして。
```

```text
/video-redub この 10 秒のコラージュ風コーヒー広告 /path/to/coffee.mp4 は BGM だけで効果音とナレーションがありません。先にフレームを抽出して、Seed Audio 1.5 にそのまま貼れる 3 トラック再アフレコ用プロンプトを作って。
```

```text
/voice-acting このセリフを感情の切り替わりと非言語タグ入りの Seed TTS 3.0 用台本に整えて、検証スクリプトも通して：「おいしい……小声で言うと、実は私のナレーションも演技も AI なんです。」
```

1 つの案件で組み合わせることもできます：監督 Skill でプランを決める → `color-logic` でキーフレームの色を調整 → 生成後に `film-review` で検収 → 音の仕上げや音声駆動の微表情演出に `video-redub` / `voice-acting` をつなぐ。

個別にインストールする場合：

```bash
npx skills add LearnPrompt/carl-design -g --skill kling-anime -a claude-code -a codex -y
npx skills add LearnPrompt/carl-design -g --skill blender-4k-world -a claude-code -a codex -y
npx skills add LearnPrompt/carl-design -g --skill video-redub -a claude-code -a codex -y
npx skills add LearnPrompt/carl-design -g --skill voice-acting -a claude-code -a codex -y
```

## 収録 Skill

| Skill | 主な用途 | 主な成果物 |
| --- | --- | --- |
| [`carl-design`](skills/carl-design/SKILL.md) | どの Skill を使うか迷うとき、複数の Skill をつなぐ案件 | 下の 10 の Skill へ振り分け。企画・台本・編集・公開は `carl-content-skills` へ戻す |
| [`color-logic`](skills/color-logic/SKILL.md) | ポスター、ブランド、商品画像、動画キーフレームの配色分析・新規設計・構造維持リカラー | 視線焦点の診断、色役割と HEX 目標値、生成プロンプトまたは文字・構図を固定した英語編集プロンプト |
| [`ai-film-director`](skills/ai-film-director/SKILL.md) | 総合監督：アイデア・脚本・参考資料から監督プラン全体を組む。映画、CM、ドキュメンタリー、アニメ、異世界制作 | 企画の核、リサーチ翻訳、必要最小限の参照アセット計画、時間軸つき絵コンテ、音響設計、最終動画プロンプト、検収チェック |
| [`cinematic-realism`](skills/cinematic-realism/SKILL.md) | 映画リアリズム：信じられる人物・物質関係・映画言語を軸にしたドラマ、CM、ファッション、実験映像 | 撮る価値のあるスクリーン上の出来事、監督手法の研究とオリジナルへの翻訳、人物と身元アセット、演技、ブロッキング、光と色、編集、音響、動画プロンプト |
| [`animation-director`](skills/animation-director/SKILL.md) | アニメ監督：手描き・ストップモーション・実験アニメの短編、CM、音楽映像 | アニメのルールカード（形・美術・タイミング・動き）、キーポーズと変形、カメラとトランジション、音と画の関係、絵コンテと生成プラン |
| [`kling-anime`](skills/kling-anime/SKILL.md) | Kling アニメ監督：一文、画像、脚本から Kling 4.5 Preview の手描き短編を作る。初心者はここから | 最初のフレームのプロンプト、秒単位の動画プロンプト、指定した秒数だけの修正。[動画つきチュートリアル](https://learnprompt.github.io/carl-design/kling-anime/)（中国語）あり |
| [`film-review`](skills/film-review/SKILL.md) | 完成映像の審査：生成済み動画、タイムライン完成版、アップロード映像の確認と検収 | タイムコード付きの見どころと問題点、重大度の分類、そのまま使う／部分修正／再生成の提案、再利用できる知見 |
| [`hyper3d-asset-workflow`](skills/hyper3d-asset-workflow/SKILL.md) | 3D アセット：Hyper3D で参照画像や既存モデルを、案件で使えるローポリ・リグ付きキャラクターにする | 参照画像のチェック、用途別のポリゴン数とトポロジー、骨格案と自然言語でのボーン編集、カスタム FBX モーション、書き出し検収リスト |
| [`blender-4k-world`](skills/blender-4k-world/SKILL.md) | Blender 4K 三次元世界：考証・プロシージャル構築から複数台／Colab レンダリング、0 フレーム再レンダリング仕上げまで | 環境診断スクリプト、SVG カメラ経路図と実写比較ブラインド審査、3 段階レンダリング、SHA-256 カット統合、0 フレーム再レンダリング音声・タイトル工程 |
| [`video-redub`](skills/video-redub/SKILL.md) | 動画の再アフレコ：雑音入り・実写・無音 AI 動画向けの Seed Audio 1.5 音響設計プロンプト作成 | 自動フレーム・原音抽出、音画診断、コピペ可能な 4 層プロンプト、3 トラック分離しやすい帯域設計と 30 言語以上の吹き替え指定 |
| [`voice-acting`](skills/voice-acting/SKILL.md) | 演技音声：Seed TTS 3.0 公式の 86 制御タグで感情豊かな台本を作成し、音声駆動の微表情演出にも活用 | 感情曲線と口語表現への書き換え、相性の良い 2 タグ組み合わせ、付属スクリプトでのホワイトリスト・競合・尺チェック、そのまま貼れる台本 |

## 実制作サンプル

### 1. `kling-anime`：一文から 45 秒の手描きアニメへ

**[動画つき初心者チュートリアルを開く](https://learnprompt.github.io/carl-design/kling-anime/)**（中国語）：インストールから完成まで 6 ステップ。音声つきの作品 10 本とプロンプトをそのまま見て、コピーできます。

| 終末で最後の髪を洗っていない男 | 一発でエンドロールまで | 天狗、吐き出せ！ |
| :---: | :---: | :---: |
| <img src="assets/kling-anime/zombie-noodle.gif" alt="ゾンビの歯が滑り、男は麺を食べ続ける" width="260" /> | <img src="assets/kling-anime/punch-credits.gif" alt="脇役が後ろへ飛び、エンドロールにつかまる" width="260" /> | <img src="assets/kling-anime/tengu-chase.gif" alt="女武者が赤い絹の天狗を追って山の町を駆ける" width="260" /> |
| 歯が滑っても、男は同じ一口を噛み続ける | 殴られた脇役がエンドロールにつかまって止まる | 全長 100 メートルの天狗が暴れても形が崩れない |

*注：作品は Kling 4.5 Preview で生成し、GIF に音声はありません。制作過程と既知の不具合は[事例記録](cases/kling-anime-01.md)、最初のフレームつきの全文は[プロンプト 3 セット](cases/kling-anime-prompts.md)を参照してください（いずれも中国語）。*

### 2. 再アフレコと音声駆動の演技：`video-redub` + `voice-acting`

雑音がある動画や無音 AI 素材に対し、`video-redub` はまずフレームを抽出して画面を確認し、具体的な物理素材と秒単位のタイミングで Seed Audio 1.5 にそのまま貼れる 4 層プロンプトを組みます。後から声・効果音・BGM の 3 トラックにきれいに分離できる帯域設計も含めます：

| コーヒーのマクロ再アフレコ（物理フォーリー同期） | 10 秒コラージュ広告の再アフレコ | 実測 3 トラック分離の波形（10.08 秒） |
| :---: | :---: | :---: |
| <img src="assets/audio/redub-coffee-macro.gif" alt="コールドブリューのマクロ再アフレコ映像" width="200" /> | <img src="assets/audio/redub-coffee-collage.gif" alt="10 秒コラージュ風コーヒー広告の再アフレコ映像" width="200" /> | <img src="assets/audio/redub-three-stems.jpg" alt="Seed Audio 1.5 から書き出した声・効果音・BGM の 3 本の独立トラック波形" width="420" /> |

呼吸・咳払い・ささやきを含む自然な演技音声（および音声参照による人物の微表情駆動）が必要な場合は、`voice-acting` で Seed TTS 3.0 の公式制御タグを付与してスクリプト検証します。同じカフェの構図で、音声駆動とテキストのみ生成を並べた比較です：

| 3 段階の冒頭演技（陶酔 → 咳払い → ささやき） | 音声参照で駆動した演技（微笑みから涙へ） | テキストのみ生成の比較（表情が硬い） |
| :---: | :---: | :---: |
| <img src="assets/audio/voice-acting-coffee-beats.gif" alt="3 段階の感情タグ音声で駆動したコーヒー導入の微表情" width="180" /> | <img src="assets/audio/voice-acting-audio-driven.gif" alt="音声参照で駆動した微表情の演技" width="320" /> | <img src="assets/audio/voice-acting-text-only.gif" alt="テキストのみで生成した比較演技" width="320" /> |

*注：GIF は画面のタイミング・微表情の変化・書き出した実測波形を示すためのものです。実際の音質やトラック分離の聴感差は音声付き原版で確認します。詳しい手順と検証結果は[事例記録](cases/audio-redub-acting-01.md)（中国語）を参照してください。*

### 3. 監督 Skill：生成前に絵コンテを審査する

以下の監督サンプル GIF はすべて実際に生成した完成映像（HappyWan 動画モデルで生成）から数秒ずつ切り出したものです。即夢（Dreamina）のキャンバス上で、まず監督 Skill に参照画像と絵コンテのプロンプトを読ませ、カメラ・物理・連続性の問題を洗い出してから生成します。

| `ai-film-director`：トラック自転車レース | 生成前に止めた 2 つの致命的な問題 |
| :---: | :---: |
| <img src="assets/director/director-track-cycling.gif" alt="トラック自転車レースの映像" width="400" /> | <img src="assets/director/director-review-cycling.jpg" alt="ai-film-director が 30 秒内のカメラ位置過多と、ディスクホイールに遮られる逆向き車載カメラを指摘" width="400" /> |
| 修正後の完成映像：前半は駆け引きをゆっくり見せ、スプリントに入るとカメラをペダルと車輪の高さまで下げる | 30 秒に 11 のカメラ位置と 9 回以上のハードカット。トラック車は後輪がディスクホイールなので、逆向き車載カメラの視界が遮られる |

| `cinematic-realism`：田舎町の野外上映、スクリーンの裏へ回る | 生成前のリアリズム指摘 |
| :---: | :---: |
| <img src="assets/director/cinematic-open-air-cinema.gif" alt="夫婦が野外上映スクリーンの裏側へ回って座る" width="400" /> | <img src="assets/director/cinematic-review-screen.jpg" alt="cinematic-realism がスクリーン支柱で遮って回り込むこと、透過光の明暗を弱くすることを提案" width="400" /> |
| カメラがスクリーンの表から裏へ回り、夫婦が左右反転した映画を見る | 13 秒の連続追従はディゾルブやジャンプカットにされやすいので、スクリーンの金属支柱に沿って回り込む。白布を透ける光の明暗はごく弱くし、顔がちらつかないようにする |

| `animation-director`：遅れてきた観客の席探し | 生成前に補った連続性の抜け |
| :---: | :---: |
| <img src="assets/director/animation-late-symphony.gif" alt="レトロカートゥーン調の遅刻客がコンサートホールの通路を進む" width="400" /> | <img src="assets/director/animation-review-seat.jpg" alt="animation-director が空席の座面が跳ね上がった状態の説明がないと指摘" width="400" /> |
| レトロカートゥーン＋ストップモーション風：跳ね上がる座面、混んだ通路、飛んでいくシルクハット | 空席の座面がいつ跳ね上がったかが書かれていなかったため、1 文足してから生成 |

同じキャンバスで監督 Skill を使って演出したほかのジャンル：

| `animation-director`：ムエタイアニメ | メカ同士の戦い | 2001 年・北京のアンダーグラウンドロック |
| :---: | :---: | :---: |
| <img src="assets/director/animation-muay-thai.gif" alt="手描き調のムエタイアニメ" width="260" /> | <img src="assets/director/director-mecha.gif" alt="ガラスの連絡通路で戦う 2 体のメカ" width="260" /> | <img src="assets/director/director-punk.gif" alt="アンダーグラウンドロックのドラマーのアップ" width="260" /> |

### 4. `ai-film-director` の出どころ：45 秒のテスト映像 10 本

`ai-film-director` の監督ノウハウはこの 10 本から抽出したものです。会話劇、異世界、アクション、CM、レトロカートゥーン、手描きアニメまで扱っています。どの作品もプロンプトで出来事が一歩ずつどう起きるかを書き、参照画像には「誰か」「どこか」「どういう構造か」と一枚ずつ役割を与えました。

| 海洋異世界『街を背負う船』（参照画像 5 枚） | 老人の微表情（演技の方向だけを指示） | 2 台のバス、1 つのカバン |
| :---: | :---: | :---: |
| <img src="assets/film/film-ship-emerge.gif" alt="灯りのともる街を背負ったクジラが海面を割って現れる" width="260" /> | <img src="assets/film/film-old-couple.gif" alt="老人の笑みがゆっくり消えていく" width="260" /> | <img src="assets/film/film-bus-fight.gif" alt="2 階建てバスの車内でカバンを奪い合う" width="260" /> |

| 存在しない CD プレーヤーの広告（4 状態の製品画像） | レトロ劇場カートゥーン：ピアノ運び | 手描きアニメ『上の階に誰かいる』（断面図で空間を指定） |
| :---: | :---: | :---: |
| <img src="assets/film/film-cd-player.gif" alt="レトロなポータブル CD プレーヤーの分解図" width="260" /> | <img src="assets/film/film-piano.gif" alt="カートゥーンの運送屋が青ざめる" width="260" /> | <img src="assets/film/film-upstairs.gif" alt="集合住宅の断面で 4 世帯が同時に音を出す" width="260" /> |

*注：この 10 本は第 3 部の監督 Skill より前に作ったものです。`ai-film-director` はこれらから抽出したもので、現行バージョンの Skill で生成した映像ではありません。*

### 5. `hyper3d-asset-workflow`：AI 3D モデルのローポリ化とリギング

AI 生成の 3D モデルを実案件で使えるポリゴン数まで減らし、ボーンを入れ、自分のモーションを適用し、書き出したファイルをローカルの 3D ソフトで一つずつ確認します。

| 自然言語でコートの裾 3 枚に独立ボーンを追加 | 外部 FBX モーションをキャラクターに適用 | 6 本脚クリーチャーのカスタム骨格 |
| :---: | :---: | :---: |
| <img src="assets/hyper3d/hyper3d-coat-rig.gif" alt="ロングコートの裾がボーンに合わせて揺れる" width="260" /> | <img src="assets/hyper3d/hyper3d-custom-fbx.gif" alt="左はアップロードした FBX の骨格モーション、右は適用後のキャラクター" width="260" /> | <img src="assets/hyper3d/hyper3d-hexapod-rig.gif" alt="自然言語で 6 本脚クリーチャーの骨格を生成" width="260" /> |

| 人物のハイポリとローポリ（同じカメラ・同じライト） | スポーツカーのハイポリとローポリ |
| :---: | :---: |
| <img src="assets/hyper3d/hyper3d-person-high-low.jpg" alt="人物のハイ／ローポリ PBR 比較" width="400" /> | <img src="assets/hyper3d/hyper3d-car-high-low.jpg" alt="スポーツカーのハイ／ローポリ PBR 比較" width="400" /> |
| 三角面 164,904 → 換算 9,042、約 94.5% 削減 | OBJ ネイティブ面 48,564 → 3,234、約 93.3% 削減 |

*注：面数はすべて書き出したファイルをローカルで実測した値です。リグは 61 関節で、そのうち 30 が指。カスタムモーションは約 10.73 秒の 1 クリップとして書き出されました。この Skill で確認済みなのは書き出しファイルの検査と、Web 版でのカスタム FBX のアップロード・適用・書き出し 1 回分です。生成から納品までの完全自動フローは未検証です。詳しくは[検証結果](skills/hyper3d-asset-workflow/核查结果.md)（中国語）を参照してください。*

### 6. `color-logic`：`SIGNAL` ポスターの配色診断と部分リカラー

目標：中央の音波を第一視認ポイントにすること。診断に基づき、濃紺と紙白のベースを保ったまま音波だけに朱オレンジを差し、ポスター構造を壊さず焦点を確立しています：

| 修正前（青白ベース・視線が分散） | 修正後（音波のみ朱オレンジで一点強調） |
| :---: | :---: |
| <img src="assets/color-signal-before.jpg" alt="SIGNAL 元の青白ポスター" width="380" /> | <img src="assets/color-signal-after.jpg" alt="SIGNAL 朱オレンジ音波に修正後" width="380" /> |

*注：この比較は `color-logic` の前バージョンによる実際の回答に基づきます。全過程は[事例記録](cases/color-logic-video-01.md)（中国語）を参照してください。Skill は配色診断・目標色・編集指示を出力し、実際の画像編集は外部の画像生成・編集ツールで実行します。*

## ディレクトリ構成

```text
carl-design/
├── README.md                    # 中国語版
├── README.en.md                 # 英語版
├── README.ja.md                 # 日本語版（本ファイル）
├── assets/                      # README 用サンプル画像・映像 GIF・3D 実測画像
├── cases/                       # 実案件の記録。1 案件 1 ファイル、工程ごとに追記
└── skills/
    ├── carl-design/             # 統合入口（ルーター）
    ├── color-logic/             # 配色ラボ Skill
    ├── ai-film-director/        # 総合監督とリファレンス
    ├── cinematic-realism/       # 映画リアリズム
    ├── animation-director/      # アニメ監督
    ├── kling-anime/             # Kling 手描きアニメ監督
    ├── film-review/             # 完成映像の審査
    ├── hyper3d-asset-workflow/  # 3D ローポリとリギング
    ├── blender-4k-world/        # Blender 4K 三次元世界再構築と複数台／Colab 高速化
    ├── video-redub/             # Seed Audio 1.5 動画の再アフレコと音響設計
    └── voice-acting/            # Seed TTS 3.0 感情・非言語タグ演技
```

## 今後の予定

- 新しい動画を企画から完成まで `cases/` に継続して記録。
- `ai-film-director` の事例パターン拡充と、レイアウト・ポスター階層・モーション系 Skill の順次統合。

## ライセンス

[MIT](LICENSE)
