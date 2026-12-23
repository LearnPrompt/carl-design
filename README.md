# Carl Design

**中文** · [English](README.en.md) · [日本語](README.ja.md)

```bash
npx skills add LearnPrompt/carl-design -g --skill '*' -a claude-code -a codex -y
```

面向视觉与影像创作者的 AI 设计、导演、声音与 3D 资产 Skill 合集：把真实项目里验证过的**配色判断、海报改稿、AI 电影与动画导演编排、成片验收、视频重配音与情绪表演配音、3D 低模与骨骼绑定、Blender 4K 三维世界重建与多机加速**做成拿来就能用的工作流。

![《背着一座城的船》成片抽帧：背着整座灯火小镇的巨鲸游过灯塔](assets/film-pilot-hero.jpg)

## Carl Design 是用来干嘛的？

大多数 AI 生成翻车，问题出在下指令之前：没想清楚**第一眼要让观众看什么**，也没想清楚**画面里的物理和叙事逻辑怎么成立**。模型的画功往往够用。

Carl Design 管的就是这一层：

1. **先做设计判断，再出生成指令**：不堆“高级感”“电影感”这类空话，先把视觉主次、色彩分工、机位意图和表演过程写实。
2. **静图、影像、声音与 3D 同一套标准**：海报、品牌、产品视觉交给 `color-logic` 管焦点和配色；影像交给五个导演 Skill，各管一段：`ai-film-director` 出完整导演方案，`cinematic-realism` 专攻可信人物、表演和电影视听语言，`animation-director` 专攻手绘、定格和实验动画，`kling-anime` 把一句话直接写成可灵手绘短片的首帧和视频提示语，`film-review` 专门审已经做出来的成片，五个都能单独使用。声音交给两个配音 Skill：`video-redub` 负责看片拆帧、写 Seed Audio 1.5 四层重配音提示语与三轨分离规划，`voice-acting` 负责用 Seed TTS 3.0 官方 86 项控制标签编排台词情绪弧线与副语言表演。3D 交给两个 Skill：`hyper3d-asset-workflow` 负责单资产低模、骨骼绑定、动作导入与导出验收，`blender-4k-world` 负责用 Blender 搭建照片级 4K 三维世界、三级渐进渲染、多机/Colab 分片调度与 0 帧重渲后期合成。
3. **从真实案例持续沉淀**：每个 Skill 都来自真实项目复盘，保留已验证的做法、对照样张与复核点；每条新项目的全过程记进 [`cases/`](cases/README.md)，下次遇到相似问题直接查。

> 与 `carl-content-skills` 的分工：`carl-content-skills` 负责选题、写稿、口播脚本、剪辑与发布；**Carl Design 专注视觉、影像与声音设计本身**：配色、海报、艺术指导、电影与动画导演方案、成片审查、视频重配音与情绪表演配音、3D 资产与 Blender 4K 三维场景制作。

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

```text
/cinematic-realism 两个人在狭窄的修车铺里争一把钥匙，帮我梳理两人的空间调度、表演节拍和镜头。
```

```text
/animation-director 设计一段手绘动画动作：纸片小人被风吹走又抓住路灯，给我动作节拍、形变和镜头。
```

```text
/kling-anime 用这句话做一条 15 秒、16:9 的手绘动画，分开给我首帧和视频提示语：狗叼着牵引绳冲到门口，主人拿下来的却是宠物医院的病历本。
```

```text
/film-review 帮我看这条 30 秒成片，评价表演和空间，指出该留用、局部修还是重做。
```

```text
/hyper3d-asset-workflow 把这张原创人物设计图做成游戏用的低模角色，保留服装细节、绑好骨骼、能导入后续动作。先检查参考图，再推荐低模参数和绑定方案，付费提交前先跟我确认费用。
```

```text
/blender-4k-world 用本机 Blender 5.2+ 重建一段 60 秒 4K 历史遗址漫游短片。先跑环境体检脚本测出分块与去噪最优配置，做完史料考据、SVG 运镜图与灰模试片经我确认后，再按完整镜头段分配本机与 Colab 渲染，后期用 finish.py 保留 0 帧重渲换声能力。
```

```text
/video-redub 这是我的 10 秒咖啡产品剪贴风视频 /path/to/coffee.mp4，原版只有干配乐没有音效和旁白。先抽帧看画面，再给我一版可直接复制进 Seed Audio 1.5 的三轨重配音提示语。
```

```text
/voice-acting 帮我把这句台词改成带情绪转折和副语言标签的 Seed TTS 3.0 表演台词，并跑校验脚本：「这杯咖啡真好喝，小声说，连我的解说声音和表演也是 AI 的。」
```

一个项目可以串起来用：导演 Skill 定方案 → `color-logic` 调关键帧色彩 → 生成后用 `film-review` 验收成片 → 需要精修声音或音频驱动微表情时接 `video-redub` / `voice-acting`。

只装单个 Skill：

```bash
npx skills add LearnPrompt/carl-design -g --skill kling-anime -a claude-code -a codex -y
npx skills add LearnPrompt/carl-design -g --skill blender-4k-world -a claude-code -a codex -y
npx skills add LearnPrompt/carl-design -g --skill video-redub -a claude-code -a codex -y
npx skills add LearnPrompt/carl-design -g --skill voice-acting -a claude-code -a codex -y
```

## 当前收录的 Skill

| Skill | 适用场景 | 核心交付 |
| --- | --- | --- |
| [`carl-design`](skills/carl-design/SKILL.md) | 不确定该用哪个 Skill，或一个项目要串起好几个 Skill | 按素材和目标分流到下面十个 Skill；选题、口播、剪辑、发布交回 `carl-content-skills` |
| [`color-logic`](skills/color-logic/SKILL.md) | 海报、品牌视觉、产品图、视频关键帧的配色分析、新建与保结构改色 | 视觉焦点诊断、颜色分工与色值参考、生图 Prompt 或锁定主体／文字／构图的英文编辑指令 |
| [`ai-film-director`](skills/ai-film-director/SKILL.md) | 综合导演：从创意、剧本或参考发展完整方案，电影、广告、纪录片、动画、异世界都能做 | 创意核心、视觉研究转译、最小充分参考资产表、带时间轴的导演分镜、声音设计、最终视频 Prompt 与成片验收 |
| [`cinematic-realism`](skills/cinematic-realism/SKILL.md) | 电影写实：以可信人物、物质关系和电影语言为核心的剧情、商业、时装与实验影像 | 值得拍的银幕事件、导演方法研究与原创转译、角色与身份资产、表演、调度、色光、剪辑与声音设计、视频 Prompt |
| [`animation-director`](skills/animation-director/SKILL.md) | 动画导演：二维手绘、定格与实验动画的短片、广告和音乐影像 | 动画规则卡（形状、美术、时间与运动）、关键姿势与形变、镜头与转场、声画关系、分镜与生成方案 |
| [`kling-anime`](skills/kling-anime/SKILL.md) | 可灵动画导演：用一句话、一张图或现成剧本做可灵 4.5 Preview 二维手绘短片，新手从这个开始 | 首帧提示语、按秒排好的完整视频提示语、指定秒数的局部改稿；附[图文视频教程](https://learnprompt.github.io/carl-design/kling-anime/) |
| [`film-review`](skills/film-review/SKILL.md) | 成片审查：已生成的视频、时间轴成片或上传影片的看片与验收 | 带时间码的亮点与问题、严重程度分级、保留／局部调整／重新生成建议、可复用经验 |
| [`hyper3d-asset-workflow`](skills/hyper3d-asset-workflow/SKILL.md) | 3D 资产：用 Hyper3D 把参考图或已有模型做成能进项目的低模、绑骨角色 | 参考图检查、按用途选的面数与拓扑、骨架方案与自然语言骨骼编辑、自定义 FBX 动作接入、导出验收清单 |
| [`blender-4k-world`](skills/blender-4k-world/SKILL.md) | Blender 4K 三维世界：从考据、程序化建场到多机/Colab 渲染与 0 帧重渲后期合成 | 开工硬件体检脚本、SVG 运镜图与左渲染右实拍盲审、三级渐进渲染、分片 SHA-256 合并、0 帧重渲换声/加片头管线 |
| [`video-redub`](skills/video-redub/SKILL.md) | 视频重配音：给有杂音、实拍或无声 AI 视频写 Seed Audio 1.5 声音设计提示语 | 自动抽帧与原声提取、声画诊断卡、四层结构化可复制提示语、三轨分离友好规划与 30+ 语种翻配写法 |
| [`voice-acting`](skills/voice-acting/SKILL.md) | 情绪表演配音：用 Seed TTS 3.0 86 项控制标签编排高表现力台词，或音频驱动人物微表情 | 情绪弧线与口语语气词改写、双标签黄金组合、自带脚本白名单与冲突/时长校验、一键可复制台词 |

## 实测效果一览

### 1. `kling-anime`：一句话做出 45 秒手绘动画

**[打开小白教程（图文加视频）](https://learnprompt.github.io/carl-design/kling-anime/)**：从安装到出片一共六步，10 条带声音的成片和提示语都能直接看、直接复制。

| 末日最后一个没洗头的人 | 一拳打到片尾 | 天狗，吐出来！ |
| :---: | :---: | :---: |
| <img src="assets/kling-anime/zombie-noodle.gif" alt="丧尸咬滑，大叔还在吃面" width="260" /> | <img src="assets/kling-anime/punch-credits.gif" alt="配角一路倒飞，抱住片尾字幕" width="260" /> | <img src="assets/kling-anime/tengu-chase.gif" alt="女将追着红绸天狗穿过山城" width="260" /> |
| 丧尸咬滑了，大叔还在嚼同一口面 | 挨打的配角飞进片尾，抱住字幕刹车 | 百米红绸天狗在山城里乱卷，身形没有散 |

*说明：成片用可灵 4.5 Preview 生成，动图没有声音。制作过程和已知瑕疵见 [案例记录](cases/kling-anime-01.md)，另有 [三套带首帧的完整提示语](cases/kling-anime-prompts.md)。*

### 2. 配音与表演驱动：`video-redub` + `voice-acting`

针对有杂音、干巴巴或无声的视频素材，`video-redub` 先自动抽帧看画面，再按物理材质和分秒节奏输出可直接复制进 Seed Audio 1.5 的四层提示语，并预留干净频段以便拆出人声、音效、配乐三条独立音轨：

| 咖啡微距重配音（物理拟音卡点） | 10 秒剪贴风广告重配音 | 实测三轨分离真实波形（10.08 秒） |
| :---: | :---: | :---: |
| <img src="assets/audio/redub-coffee-macro.gif" alt="冷萃气泡咖啡微距重配音片段" width="200" /> | <img src="assets/audio/redub-coffee-collage.gif" alt="10 秒复古剪贴风冷萃咖啡广告重配音片段" width="200" /> | <img src="assets/audio/redub-three-stems.jpg" alt="Seed Audio 1.5 导出的人声、音效、配乐三条独立音轨真实波形" width="420" /> |

需要人物说出带呼吸气口和情绪转折的台词（或用声音参考驱动人物微表情）时，`voice-acting` 把干台词改成带 Seed TTS 3.0 官方控制标签的表演台词并经脚本校验。同一咖啡馆机位下，用情绪音频驱动表演 vs 纯文字直接生成的微表情对照如下：

| 真人三段微表情（陶醉 → 呛咳 → 耳语） | 音频参考驱动表演（轻笑转眼眶湿润落泪） | 纯文字生成对照（神态较平） |
| :---: | :---: | :---: |
| <img src="assets/audio/voice-acting-coffee-beats.gif" alt="三段情绪标签驱动的咖啡开场微表情" width="180" /> | <img src="assets/audio/voice-acting-audio-driven.gif" alt="音频参考驱动的人物微表情表演" width="320" /> | <img src="assets/audio/voice-acting-text-only.gif" alt="纯文字直接生成的对比表演" width="320" /> |

*说明：仓库内动图仅用于展示画面动作、表情起伏与真实分轨波形，声音质感与听感差异以带音轨原片回放为准。完整过程与校验数据见 [案例记录](cases/audio-redub-acting-01.md)。*

### 3. 导演 Skill：生成前先审分镜

下面的导演动图截自实际生成的成片，每段几秒，成片用 HappyWan 视频模型生成。在即梦画布里，先让导演 Skill 读一遍参考图和分镜提示语，挑出机位、物理和连续性上的问题，改好以后再生成。

| `ai-film-director`：场地自行车竞速 | 生成前拦下的两处硬伤 |
| :---: | :---: |
| <img src="assets/director/director-track-cycling.gif" alt="场地自行车竞速成片片段" width="400" /> | <img src="assets/director/director-review-cycling.jpg" alt="ai-film-director 指出 30 秒内机位过多、封闭后轮挡住反向车载机位" width="400" /> |
| 改完后的成片：前半段放慢拍两人对峙，发力后镜头压低到脚踏和车轮 | 30 秒塞了 11 个机位、9 次以上硬切；场地车是封闭后轮，反向车载机位会被挡住视线 |

| `cinematic-realism`：县城露天电影，绕到银幕背面 | 生成前的写实提醒 |
| :---: | :---: |
| <img src="assets/director/cinematic-open-air-cinema.gif" alt="一对夫妻绕到露天电影银幕背面坐下" width="400" /> | <img src="assets/director/cinematic-review-screen.jpg" alt="cinematic-realism 建议用银幕支架遮挡完成绕行，并压低透射光的明暗变化" width="400" /> |
| 摄影机从银幕正面绕到背面，夫妻坐下看左右颠倒的电影 | 13 秒连续跟拍容易被模型做成溶解或跳切，改为贴着银幕支架绕过去；白布透射光的明暗变化要弱，避免人脸忽明忽暗 |

| `animation-director`：迟到的观众找座位 | 生成前补上的连续性漏洞 |
| :---: | :---: |
| <img src="assets/director/animation-late-symphony.gif" alt="复古卡通风格的迟到观众在音乐厅过道找座位" width="400" /> | <img src="assets/director/animation-review-seat.jpg" alt="animation-director 指出空座椅垫翻合没有交代" width="400" /> |
| 复古卡通加定格质感：翻折的椅垫、拥挤的过道、乱飞的礼帽 | 一个空座位的椅垫什么时候翻起来没有交代，补上一句后再提交生成 |

同一画布里还用导演 Skill 编排了另外几种题材：

| `animation-director`：泰拳动画 | 机甲对战 | 2001 年北京地下摇滚 |
| :---: | :---: | :---: |
| <img src="assets/director/animation-muay-thai.gif" alt="手绘风格泰拳动画" width="260" /> | <img src="assets/director/director-mecha.gif" alt="两台机甲在玻璃连廊里对战" width="260" /> | <img src="assets/director/director-punk.gif" alt="地下摇滚乐队鼓手特写" width="260" /> |

### 4. `ai-film-director` 的经验来源：10 条 45 秒实测片

`ai-film-director` 的导演经验来自这 10 条实测片，题材包括文戏、异世界、武戏、广告、复古卡通和手绘动画。每条片子在提示语里写清事件怎么一步步发生，再给每张参考图分好工，比如哪张定人物、哪张定场景、哪张定结构。

| 海洋异世界《背着一座城的船》（5 张参考图） | 老夫妻的微表情（只给了表演方向） | 两辆巴士抢一个包 |
| :---: | :---: | :---: |
| <img src="assets/film/film-ship-emerge.gif" alt="巨鲸背着灯火小镇破水而出" width="260" /> | <img src="assets/film/film-old-couple.gif" alt="老先生笑容慢慢收住" width="260" /> | <img src="assets/film/film-bus-fight.gif" alt="双层巴士车厢里争夺文件包" width="260" /> |

| 不存在的 CD 机广告（4 种状态的产品图） | 复古剧场卡通：搬钢琴 | 手绘动画《楼上有人》（剖面图定空间） |
| :---: | :---: | :---: |
| <img src="assets/film/film-cd-player.gif" alt="复古便携 CD 机爆炸拆解" width="260" /> | <img src="assets/film/film-piano.gif" alt="卡通搬运工惊恐表情" width="260" /> | <img src="assets/film/film-upstairs.gif" alt="居民楼剖面里四户人家同时发出声音" width="260" /> |

*说明：这组成片早于第 3 部分的四个导演 Skill。`ai-film-director` 是从这批片子里总结出来的，这些片子不是用现在这一版 Skill 生成的。*

### 5. `hyper3d-asset-workflow`：AI 3D 模型的低模与骨骼绑定

把 AI 生成的 3D 模型降到实际项目能用的面数，绑上骨骼，接入自己的动作，再导出到本地 3D 软件逐项检查。

| 自然语言给三片衣摆加独立骨链 | 外部 FBX 动作套用到角色 | 六足生物的自定义骨架 |
| :---: | :---: | :---: |
| <img src="assets/hyper3d/hyper3d-coat-rig.gif" alt="长外套角色衣摆随骨骼摆动" width="260" /> | <img src="assets/hyper3d/hyper3d-custom-fbx.gif" alt="左为上传的 FBX 骨架动作，右为套用后的角色" width="260" /> | <img src="assets/hyper3d/hyper3d-hexapod-rig.gif" alt="用自然语言为六足生物生成骨架" width="260" /> |

| 人物高模与低模（同机位、同灯光） | 跑车高模与低模 |
| :---: | :---: |
| <img src="assets/hyper3d/hyper3d-person-high-low.jpg" alt="人物高低模 PBR 对照" width="400" /> | <img src="assets/hyper3d/hyper3d-car-high-low.jpg" alt="跑车高低模 PBR 对照" width="400" /> |
| 164,904 个三角面 → 折算 9,042 个，减少约 94.5% | OBJ 原生面 48,564 → 3,234，减少约 93.3% |

*说明：面数都是导出文件后在本地实测的。骨骼绑定实测 61 个关节，其中手指 30 个；自定义动作套用后导出了一条约 10.73 秒的完整动作。这个 Skill 核对过导出文件，也跑通了一次网页端的自定义 FBX 上传和导出；从生成到交付的全自动流程还没验证，详见 [核查结果](skills/hyper3d-asset-workflow/核查结果.md)。*

### 6. `color-logic`：`SIGNAL` 海报配色诊断与局部改色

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
├── assets/                      # README 展示用样张、成片动图与 3D 实测图
├── cases/                       # 真实项目案例，一个项目一份，按阶段追加
└── skills/
    ├── carl-design/             # 统一入口路由
    ├── color-logic/             # 色彩实验室
    ├── ai-film-director/        # 综合导演与参考方法卡
    ├── cinematic-realism/       # 电影写实
    ├── animation-director/      # 动画导演
    ├── kling-anime/             # 可灵手绘动画导演
    ├── film-review/             # 成片审查
    ├── hyper3d-asset-workflow/  # 3D 低模与骨骼绑定
    ├── blender-4k-world/        # Blender 4K 三维世界重建与多机/Colab 加速
    ├── video-redub/             # Seed Audio 1.5 视频重配音与声音设计
    └── voice-acting/            # Seed TTS 3.0 情绪与副语言标签表演
```

## 后续路线

- 持续往 `cases/` 追加新视频从选题到成片的全过程。
- 补充 `ai-film-director` 的多场景案例与更多视觉设计 Skill（排版、海报结构、动态视觉等）。

## 协议

[MIT](LICENSE)
