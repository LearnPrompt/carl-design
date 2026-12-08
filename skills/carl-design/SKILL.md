---
name: carl-design
description: Carl Design 的统一入口。按手里的素材和要交的东西，把配色、海报、品牌视觉交给 color-logic，把短片、广告、动画、异世界影像的导演编排与成片验收交给 ai-film-director；选题、口播、剪辑、发布交回 carl-content-skills。
disable-model-invocation: true
---

# Carl Design 路由

先看用户手里有什么、要交什么，选一条最贴合的路，说一句为什么，然后调用对应 Skill。用户已点名某个 Skill 时直接走它，不再分流。已授权执行时直接读并遵循目标 Skill 的完整说明，不让用户再叫一次。只有答案会改变路由时才问一个问题。

| 用户此刻要的结果 | 交给 |
|---|---|
| 看一张图的配色、找第一眼焦点、给海报或关键帧改色 | `color-logic` |
| 从 Brief 做海报、品牌、产品配色或出生图 Prompt | `color-logic` |
| 短片、广告、纪录片、音乐影像、动画、动作戏或异世界的创意与导演方案 | `ai-film-director` |
| 角色、场景、产品参考资产规划，分镜、声音设计、最终视频 Prompt | `ai-film-director` |
| 已生成的成片要审查、定留用或重做 | `ai-film-director` |
| 选题、写稿、口播脚本、剪辑、封面标题、发布与复盘 | 交回 `carl-content-skills` 的 `carl-content` 路由 |

- 交给 `color-logic` 时带上目标（第一眼要看到什么、用在哪）、参考图和必须保留的元素（文字、主体、构图、品牌色）。
- 交给 `ai-film-director` 时带上已确认的概念、角色、资产和当前所处阶段，从那一步接着做，不重做已定的部分。
- 一个项目同时涉及两边时，按交付顺序串起来：例如短片的关键帧先由 `ai-film-director` 定镜头，再由 `color-logic` 调色彩主次。
- 目标 Skill 不在当前会话的可用 Skill 列表里时，直说缺哪个入口并交出可执行的交接信息，不说已经交给它。
- 路由不改变目标 Skill 的限制。本仓库的 Skill 只出判断、方案和指令，不自带出图或出片能力；没有实际生成或回图时，不说已经改好或通过验收。
- 做完一条值得留的项目，在 carl-design 仓库的 `cases/` 目录按同名模板追加案例记录：同一个项目只用一份文件，按阶段往下写。
