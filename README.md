# Carl Design

**中文** · [English](README.en.md) · [日本語](README.ja.md)

```bash
npx skills add LearnPrompt/carl-design -g --skill '*' -a claude-code -a codex -y
```

面向视觉与影像创作者的 AI 设计与导演 Skill 合集：把真实项目里验证过的**配色判断、海报改稿、AI 电影导演编排、资产约束与成片验收**做成拿来就能用的工作流。

![《背着一座城的船》成片抽帧：背着整座灯火小镇的巨鲸游过灯塔](assets/film-pilot-hero.jpg)

## Carl Design 是用来干嘛的？

大多数 AI 生成翻车，问题出在下指令之前：没想清楚**第一眼要让观众看什么**，也没想清楚**画面里的物理和叙事逻辑怎么成立**。模型的画功往往够用。

Carl Design 管的就是这一层：

1. **先做设计判断，再出生成指令**：不堆“高级感”“电影感”这类空话，先把视觉主次、色彩分工、机位意图和表演过程写实。
2. **静图与影像同一套标准**：海报、品牌、产品视觉交给 `color-logic` 管焦点和配色；短片、广告、动画与异世界影像交给 `ai-film-director` 管创意、资产、分镜、声音和成片验收。
3. **从真实案例持续沉淀**：每个 Skill 都来自真实项目复盘，保留已验证的做法、对照样张与复核点；每条新项目的全过程记进 [`cases/`](cases/README.md)，下次遇到相似问题直接查。

> 与 `carl-content-skills` 的分工：`carl-content-skills` 负责选题、写稿、口播脚本、剪辑与发布；**Carl Design 专注视觉与影像本身**：配色、海报、艺术指导、电影导演方案与画面质量验收。

## 怎么用

发一张图、一段 Brief 或一个故事想法。不确定该找谁就叫统一入口 `carl-design`，它按素材和目标自动分流；知道要什么就直接点名对应 Skill（Claude Code 用 `/skill-name`，Codex 用 `$skill-name`）：

```text
/carl-design 这是一张活动海报和一段 45 秒短片的想法，先帮我看该从哪一步做起。
```

```text
/ai-film-director 我想拍一条 45 秒的海洋异世界短片：人类在巨鲸背上建了一座会移动的小镇，从老引航员提灯出海拍到巨鲸破水而出，帮我做资产清单、分镜和最终视频 Prompt。
```

```text
/color-logic 这是我的活动海报初稿，希望观众第一眼先看到中间的声波图形，帮我诊断配色并给一条保结构的英文改图指令。
```

只装单个 Skill：

```bash
npx skills add LearnPrompt/carl-design -g --skill color-logic -a claude-code -a codex -y
```

## 当前收录的 Skill

| Skill | 适用场景 | 核心交付 |
| --- | --- | --- |
| [`carl-design`](skills/carl-design/SKILL.md) | 不确定该用哪个 Skill，或一个项目同时涉及配色和影像 | 按素材和目标分流到下面两个 Skill；选题、口播、剪辑、发布交回 `carl-content-skills` |
| [`color-logic`](skills/color-logic/SKILL.md) | 海报、品牌视觉、产品图、视频关键帧的配色分析、新建与保结构改色 | 视觉焦点诊断、颜色分工与色值参考、生图 Prompt 或锁定主体／文字／构图的英文编辑指令 |
| [`ai-film-director`](skills/ai-film-director/SKILL.md) | AI 电影、剧情短片、商业广告、纪录片、实验影像、动画、动作戏、异世界创作 | 创意核心、视觉研究转译、最小充分参考资产表、带时间轴的导演分镜、声音设计、最终视频 Prompt 与成片验收 |

## 实测效果一览

### 1. `ai-film-director`：海洋异世界《背着一座城的船》（45 秒直出成片抽帧）

通过「茶杯与引航站 → 巨鲸破水 → 巨鲸之眼 → 背城全景 → 背上木构工坊」五级尺度递进，把原创生物、承重建筑与人物日常统一到同一套物质逻辑里（以下为 45 秒实测成片的临时静帧预览）：

| 巨鲸破水而出（人物提灯对视） | 巨鲸之眼雨夜特写 | 巨鲸背上的木构城镇与日常施工 |
| :---: | :---: | :---: |
| ![破水而出](assets/film-pilot-emerge.jpg) | ![巨鲸之眼](assets/film-pilot-eye.jpg) | ![背上城镇施工](assets/film-pilot-town.jpg) |

*说明：静帧用于直观展示构图、光影质感与世界观尺度；完整动态运镜、对白与音画同步以原片回放为准。*

### 2. `color-logic`：`SIGNAL` 海报配色诊断与局部改色

目标：让观众第一眼先看到画面中央的声波。诊断后保留原有墨蓝与纸白基调，只给声波加一处朱橙色强调，避免大面积换色破坏海报结构：

| 原图（蓝白基调，视线分散） | 改色后（局部朱橙声波，第一眼锁定焦点） |
| :---: | :---: |
| <img src="assets/color-signal-before.jpg" alt="SIGNAL 蓝白原图" width="380" /> | <img src="assets/color-signal-after.jpg" alt="SIGNAL 朱橙声波改色后" width="380" /> |

*说明：这组对照出自 `color-logic` 上一版的真实回复，完整过程见 [案例记录](cases/color-logic-video-01.md)。Skill 输出配色判断、色值参考与英文编辑指令，实际出图由外部图像生成／编辑工具执行。*

## 仓库结构

```text
carl-design/
├── README.md                    # 中文总览（本文件）
├── README.en.md                 # English overview
├── README.ja.md                 # 日本語概要
├── assets/                      # README 展示用样张与成片抽帧
├── cases/                       # 真实项目案例，一个项目一份，按阶段追加
└── skills/
    ├── carl-design/             # 统一入口路由
    ├── color-logic/             # 色彩实验室
    └── ai-film-director/        # AI 电影导演 Skill 与参考方法卡
```

## 后续路线

- 持续往 `cases/` 追加新视频从选题到成片的全过程。
- 补充 `ai-film-director` 的多场景案例与更多视觉设计 Skill（排版、海报结构、动态视觉等）。

## 协议

[MIT](LICENSE)
