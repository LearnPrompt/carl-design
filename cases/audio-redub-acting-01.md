# 配音与表演驱动实测：商业广告重配音（video-redub）与情绪标签控表演（voice-acting）

- 用到的 Skill：`video-redub`、`voice-acting`
- 当前状态：脚本、生成素材、三轨音频与校验脚本实测已录入；发布后数据待补
- 证据存放：原始视频、三轨 WAV 音频与多语种翻配样片存放在项目素材库，仓库内仅保留脱敏后的演示动图与真实波形图

## 阶段记录

### 开场钩子：冷萃咖啡微距重配音 + 真人三段式情绪表演

- 证据：冷萃气泡咖啡微距产品片（`assets/audio/redub-coffee-macro.gif`）与真人三段式微表情片段（`assets/audio/voice-acting-coffee-beats.gif`）。
- 实际动作：
  1. 产品微距段用 `video-redub` 按物理材质拆解液体倾倒、金属拉环爆气、方冰撞击杯壁与密集气泡声，交给 Seed Audio 1.5 重配。
  2. 真人端杯揭秘段用 `voice-acting` 编排 3 折情绪弧线，并经 `scripts/validate_tts_tags.py` 校验通过（5 个合法标签，零报错，预估时长 7.2 秒）：
     ```text
     [soft][happy]嗯……这美味……[coughs]咳咳！[whispering][chuckles]小声说，连我的解说声音和表演，也是 AI 的。
     ```
  3. 用 Seed TTS 3.0 合成带呼吸气口、呛咳与贴麦耳语的音频，再以音频参考驱动人物视频表演（闭眼陶醉 → 缩肩呛咳 → 掩口凑近耳语）。
- 结果：声画节奏与人物微表情连贯自然，前 10 秒直接完成「声画即证据」的开场揭秘。

### Part 1 · 4 步重配音（`video-redub` + Seed Audio 1.5）

- 证据：10.03 秒复古剪贴风冷萃咖啡广告片（`assets/audio/redub-coffee-collage.gif`），以及 Seed Audio 1.5 音频分离后导出的三条 10.08 秒独立立体声音轨真实波形（`assets/audio/redub-three-stems.jpg`）。
- 实际动作：
  1. 运行 `skills/video-redub/scripts/extract_video_context.py` 自动获取精确时长（10.03 秒、1080×1920）、按秒抽帧并提取原音轨。
  2. 诊断原片问题（原版仅垫配乐、缺少贴合画面的物理材质拟音与旁白），按四层导演框架（全局设定、配乐风格、人声风格、分秒音画同步与负向约束）写出直接可复制的提示语。
  3. 交给 Seed Audio 1.5 全能配音生成，再做三轨分离（人声轨 / 音效轨 / 配乐轨）与多语种翻配验证（实测导出 4 组不同语种的人声翻配片段）。
- 结果：
  - 导出的人声、音效、配乐三条音轨各自独立、频段干净，后期可单独压低配乐或替换单轨。
  - 按时间轴绑定的撕纸、冰块、倒液与气泡声贴合切镜节奏，旁白不抢戏。

| 剪贴风 10 秒重配音成片 | 实测三轨分离真实波形（10.08 秒） |
| :---: | :---: |
| <img src="../assets/audio/redub-coffee-collage.gif" alt="10 秒复古剪贴风冷萃咖啡广告重配音成片" width="240" /> | <img src="../assets/audio/redub-three-stems.jpg" alt="Seed Audio 1.5 导出的人声、音效、配乐三条独立音轨真实波形" width="460" /> |

### Part 2 · 2 步控表演（`voice-acting` + Seed TTS 3.0）

- 证据：同一咖啡馆中近景机位下的两组人物表演对照——左为用 `voice-acting` 写好情绪与副语言标签、经 Seed TTS 3.0 合成音频后驱动的人物表演（`assets/audio/voice-acting-audio-driven.gif`）；右为纯文字提示词直接生成的表演对照组（`assets/audio/voice-acting-text-only.gif`）。
- 实际动作：
  1. 用 `voice-acting` 把平淡台词改成带情绪转折和生理副语言标签的口语台词，并通过自带脚本核验 86 项官方标签白名单、防互斥冲突与预估时长。
  2. 用 Seed TTS 3.0 生成饱含呼吸起伏的参考音频，再交由视频生成模型以音频驱动口型与面部微表情。
- 结果：音频驱动组呈现出从轻笑、眼神游移到眼眶湿润落泪的连续表演弧线；纯文字对照组眼神与面部肌肉明显更平、更僵硬。

| 音频参考驱动表演（情绪渐进至落泪） | 纯文字生成对照（神态较平） |
| :---: | :---: |
| <img src="../assets/audio/voice-acting-audio-driven.gif" alt="音频参考驱动的人物微表情表演" width="380" /> | <img src="../assets/audio/voice-acting-text-only.gif" alt="纯文字直接生成的对比表演" width="380" /> |

## 说明与待补

- 仓库内 GIF 仅展示画面动作、表情起伏与实测波形，实际声音质感、三轨听感差异与多语种人声同步需以带音轨原片回放为准。
- 待补：视频正式发布后的完播与互动复盘数据。
