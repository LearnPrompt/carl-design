# Carl Design

[中文](README.md) · **English** · [日本語](README.ja.md)

```bash
npx skills add LearnPrompt/carl-design -g --skill '*' -a claude-code -a codex -y
```

An AI design, film-directing, audio, and 3D skill suite for visual and video creators: turning field-tested **color judgment, poster edits, AI film and animation direction, finished-video review, video redubbing & voice acting, 3D low-poly and rigging, and Blender 4K 3D world reconstruction with multi-machine acceleration** into reusable agent workflows.

![Frame from *The Ship That Carries a City*: a colossal whale carrying a lit town past a lighthouse](assets/film-pilot-hero.jpg)

## What Carl Design Is For

Most AI visuals go wrong before the prompt is written: nobody decided **what the viewer should see first**, or **how the physics, space, and story logic actually hold together**. The model's rendering is usually good enough.

Carl Design works on that layer:

1. **Design decisions before generation prompts**: Replace vague adjectives like "cinematic" or "premium" with concrete visual hierarchy, color roles, camera intent, and observable acting beats.
2. **One standard across stills, video, audio, and 3D**: `color-logic` handles focal point, color allocation, and structure-safe edits for posters, brands, and products. Moving images go to five directing skills, each covering one job: `ai-film-director` builds the full directing plan, `cinematic-realism` focuses on believable characters, performance, and cinematic language, `animation-director` focuses on hand-drawn, stop-motion, and experimental animation, `kling-anime` turns one sentence into first-frame and video prompts for hand-drawn Kling shorts, and `film-review` reviews finished videos; each works on its own. Audio goes to two skills: `video-redub` extracts frames and writes 4-layer Seed Audio 1.5 redubbing prompts designed for clean 3-stem separation, and `voice-acting` turns flat lines into expressive Seed TTS 3.0 scripts validated against all 86 official inline tags. 3D goes to two skills: `hyper3d-asset-workflow` handles low-poly, rigging, motion import, and export checks for standalone assets, while `blender-4k-world` builds photoreal 4K 3D worlds in Blender with 3-tier progressive rendering, multi-machine/Colab segment scheduling, and 0-frame-rerender finishing.
3. **Grounded in real production cases**: Every skill distills proven workflows, visual comparisons, and review checklists from real projects. Each new project is logged end to end in [`cases/`](cases/README.md), so the next similar problem starts from what actually worked.

> How it relates to `carl-content-skills`: `carl-content-skills` handles topics, articles, scripts, editing, and publishing. **Carl Design focuses strictly on visual design, filmmaking, and sound**: color, posters, art direction, film and animation directing plans, finished-video review, video redubbing & voice acting, 3D assets, and Blender 4K 3D world production.

## Quick Start

Drop in an image, a brief, or a story idea. If you're not sure which skill fits, call the `carl-design` router and it dispatches by your assets and goal; otherwise call a skill directly (`/skill-name` in Claude Code, `$skill-name` in Codex):

```text
/carl-design Here's an event poster and an idea for a 45-second short. Tell me where to start.
```

```text
/ai-film-director I want to direct a 45-second ocean otherworld short: humans built a moving town on the back of a giant whale, starting from an old harbor pilot walking out with a lantern to the whale breaking the surface. Plan the reference assets, timeline storyboard, and final video prompt.
```

```text
/color-logic Here is my draft event poster. I want viewers to notice the center soundwave first. Diagnose the color hierarchy and give me a structure-preserving English edit prompt.
```

```text
/cinematic-realism Two people fight over a key in a cramped repair shop. Work out their blocking, acting beats, and shots.
```

```text
/animation-director Design a hand-drawn action beat: a paper figure gets blown away by the wind and grabs a streetlight. Give me the key poses, deformation, and camera.
```

```text
/kling-anime Turn this into a 15-second 16:9 hand-drawn short, with separate first-frame and video prompts: a dog runs to the door with its leash, but its owner takes down a vet record instead.
```

```text
/film-review Review this 30-second cut. Assess the acting and space, and tell me what to keep, fix locally, or regenerate.
```

```text
/hyper3d-asset-workflow Turn this original character design into a low-poly game character: keep the costume details, rig it, and make it ready for imported motion. Check the reference images first, then recommend low-poly settings and a rigging plan. Confirm the cost with me before any paid submission.
```

```text
/blender-4k-world Rebuild a 60-second 4K historical-site walkthrough in local Blender 5.2+. Run the preflight check first to benchmark tile size and denoiser settings, get my sign-off on the SVG camera route and clay preview, then schedule full segments across local machines and Colab with 0-frame-rerender audio finishing.
```

```text
/video-redub Here is my 10-second collage-style coffee ad /path/to/coffee.mp4. It only has flat background music with no foley or voiceover. Extract frames first, then give me a copy-ready 3-track Seed Audio 1.5 redub prompt.
```

```text
/voice-acting Turn this dry line into an expressive Seed TTS 3.0 script with emotional turns and vocal tags, then run the validator: "Mmm, this tastes amazing—whispering, actually even my narration and acting are AI."
```

Skills chain within one project: a directing skill sets the plan → `color-logic` tunes keyframe color → `film-review` signs off on the generated cut → `video-redub` / `voice-acting` upgrade the soundtrack or drive vocal micro-expressions.

Install a single skill:

```bash
npx skills add LearnPrompt/carl-design -g --skill kling-anime -a claude-code -a codex -y
npx skills add LearnPrompt/carl-design -g --skill blender-4k-world -a claude-code -a codex -y
npx skills add LearnPrompt/carl-design -g --skill video-redub -a claude-code -a codex -y
npx skills add LearnPrompt/carl-design -g --skill voice-acting -a claude-code -a codex -y
```

## Included Skills

| Skill | Best For | Core Deliverables |
| --- | --- | --- |
| [`carl-design`](skills/carl-design/SKILL.md) | Not sure which skill to use, or a project that chains several skills | Routes to the ten skills below; hands topics, scripts, editing, and publishing back to `carl-content-skills` |
| [`color-logic`](skills/color-logic/SKILL.md) | Color analysis, creation, and structure-preserving recoloring for posters, brands, products, and video keyframes | Focal-point diagnosis, color role allocation with HEX targets, generation prompt or locked-structure English edit prompt |
| [`ai-film-director`](skills/ai-film-director/SKILL.md) | General directing: full plans from an idea, script, or references for films, commercials, documentaries, animation, and worldbuilding | Core concept, visual research translation, minimal reference-asset plan, timed storyboard, sound direction, final video prompt, and review checklist |
| [`cinematic-realism`](skills/cinematic-realism/SKILL.md) | Cinematic realism: narrative, commercial, fashion, and experimental films built on believable characters, physical worlds, and film language | A screen event worth shooting, director-method research turned into original choices, character and identity assets, performance, blocking, light and color, editing, sound, video prompt |
| [`animation-director`](skills/animation-director/SKILL.md) | Animation directing: hand-drawn, stop-motion, and experimental shorts, ads, and music videos | Animation rule card (shape, art, timing, motion), key poses and deformation, camera and transitions, sound-picture design, storyboard and generation plan |
| [`kling-anime`](skills/kling-anime/SKILL.md) | Kling animation directing: hand-drawn shorts for Kling 4.5 Preview from one sentence, an image, or a script. Beginners start here | First-frame prompt, full second-by-second video prompt, targeted rewrites of chosen seconds, plus an [illustrated video tutorial](https://learnprompt.github.io/carl-design/kling-anime/) (Chinese) |
| [`film-review`](skills/film-review/SKILL.md) | Finished-video review: generated clips, timeline cuts, or uploaded films | Timecoded highlights and issues, severity levels, keep / local fix / regenerate recommendations, reusable lessons |
| [`hyper3d-asset-workflow`](skills/hyper3d-asset-workflow/SKILL.md) | 3D assets: turn reference images or existing models into project-ready low-poly, rigged characters with Hyper3D | Reference-image checks, polycount and topology by use case, skeleton plan and natural-language bone editing, custom FBX motion, export checklist |
| [`blender-4k-world`](skills/blender-4k-world/SKILL.md) | Blender 4K 3D worlds: photoreal scene reconstruction, multi-machine/Colab rendering, and 0-frame-rerender finishing | Hardware preflight script, SVG camera map & render-vs-photo blind review, 3-tier progressive rendering, SHA-256 segment assembly, 0-frame-rerender audio/title pipeline |
| [`video-redub`](skills/video-redub/SKILL.md) | Video redubbing: write Seed Audio 1.5 sound-design prompts for noisy, live-action, or silent AI clips | Automatic frame & original-audio extraction, audio-visual diagnosis, copy-ready 4-layer prompt, clean 3-stem separation & 30+ language dubbing structure |
| [`voice-acting`](skills/voice-acting/SKILL.md) | Emotional voice acting: craft Seed TTS 3.0 scripts with 86 inline control tags, or drive character micro-expressions from audio | Emotional arc & spoken-word rewrite, complementary tag pairs, bundled whitelist/conflict/duration validator, copy-ready line |

## Sample Outputs

### 1. `kling-anime`: one sentence to a 45-second hand-drawn short

**[Open the beginner tutorial with video](https://learnprompt.github.io/carl-design/kling-anime/)** (in Chinese): six steps from install to finished clip, with 10 films with sound and prompts you can copy.

| The Last Unwashed Man | Punched into the Credits | Spit It Out, Tengu! |
| :---: | :---: | :---: |
| <img src="assets/kling-anime/zombie-noodle.gif" alt="A zombie bite slips while the man keeps eating noodles" width="260" /> | <img src="assets/kling-anime/punch-credits.gif" alt="A stuntman flies backward and grabs the end credits" width="260" /> | <img src="assets/kling-anime/tengu-chase.gif" alt="A warrior chases a red silk Tengu through a mountain town" width="260" /> |
| The bite slips off; he is still chewing the same noodles | Punched out of the film, he brakes on the end credits | A 100-metre silk Tengu whips through town and holds its shape |

*Note: Films were generated with Kling 4.5 Preview; the GIFs have no sound. See the [case log](cases/kling-anime-01.md) for the process and known flaws, and [three full prompt sets with first frames](cases/kling-anime-prompts.md) (both in Chinese).*

### 2. Video redubbing & audio-driven acting: `video-redub` + `voice-acting`

For noisy, dry, or silent clips, `video-redub` extracts frames first, then writes a copy-ready 4-layer Seed Audio 1.5 prompt anchored to concrete physical foley and exact timestamps, keeping frequency headroom clean for 3-track stem separation (Vocal / SFX / BGM):

| Cold-brew macro foley redub | 10s collage ad redub | Measured 3-track stem waveforms (10.08s) |
| :---: | :---: | :---: |
| <img src="assets/audio/redub-coffee-macro.gif" alt="Cold-brew macro redub clip" width="200" /> | <img src="assets/audio/redub-coffee-collage.gif" alt="10-second vintage collage coffee ad redub clip" width="200" /> | <img src="assets/audio/redub-three-stems.jpg" alt="Real separated vocal, SFX, and BGM waveforms exported from Seed Audio 1.5" width="420" /> |

When a line needs natural breath, coughing, whispers, or audio-driven facial acting, `voice-acting` rewrites dry copy with validated Seed TTS 3.0 inline tags. Under the same café setup, audio-driven acting vs. text-only generation:

| 3-beat intro (bliss → cough → whisper) | Audio-driven acting (smile shifts to tears) | Text-only control (flatter delivery) |
| :---: | :---: | :---: |
| <img src="assets/audio/voice-acting-coffee-beats.gif" alt="Three-beat coffee intro micro-expressions driven by tagged audio" width="180" /> | <img src="assets/audio/voice-acting-audio-driven.gif" alt="Audio-driven micro-expression acting" width="320" /> | <img src="assets/audio/voice-acting-text-only.gif" alt="Text-only comparison acting" width="320" /> |

*Note: Silent GIFs show visual timing, facial micro-expressions, and real exported waveforms; actual sound fidelity and stem listening require the full clips with audio. Full workflow and validation notes are in the [case log](cases/audio-redub-acting-01.md) (Chinese).*

### 3. Directing skills: review the storyboard before generating

Every directing animation below is a few seconds clipped from an actually generated film (generated with the HappyWan video model). Inside the Jimeng (Dreamina) canvas, a directing skill first reads the reference images and the storyboard prompt, flags camera, physics, and continuity problems, and only then does the shot get generated.

| `ai-film-director`: track-cycling race | Two hard flaws caught before generation |
| :---: | :---: |
| <img src="assets/director/director-track-cycling.gif" alt="Track-cycling race clip" width="400" /> | <img src="assets/director/director-review-cycling.jpg" alt="ai-film-director flags too many setups in 30 seconds and a reverse bike-mounted camera blocked by a disc wheel" width="400" /> |
| The revised film: a slow tactical standoff first, then the camera drops to pedals and wheels once they sprint | 11 setups and 9+ hard cuts crammed into 30 seconds; track bikes use a disc rear wheel, which blocks the reverse bike-mounted camera |

| `cinematic-realism`: small-town open-air cinema, walking behind the screen | Realism notes before generation |
| :---: | :---: |
| <img src="assets/director/cinematic-open-air-cinema.gif" alt="A couple walks around to the back of an open-air cinema screen" width="400" /> | <img src="assets/director/cinematic-review-screen.jpg" alt="cinematic-realism suggests using the screen frame as a wipe and keeping projected light changes subtle" width="400" /> |
| The camera moves from the front of the screen to the back, where the couple sits down to watch the mirrored film | A 13-second continuous follow tends to become a dissolve or jump cut, so the camera skims the screen's metal frame instead; light through the sheet should barely flicker, so faces don't strobe |

| `animation-director`: a latecomer looking for a seat | A continuity gap fixed before generation |
| :---: | :---: |
| <img src="assets/director/animation-late-symphony.gif" alt="A retro-cartoon latecomer squeezes along a concert-hall aisle" width="400" /> | <img src="assets/director/animation-review-seat.jpg" alt="animation-director notes that an empty seat's flip-up cushion is never set up" width="400" /> |
| Retro cartoon with a stop-motion feel: flip-up seats, a crowded aisle, a runaway top hat | The flip-up state of one empty seat was never established; one added line fixed it before submitting |

More genres directed in the same canvas:

| `animation-director`: Muay Thai animation | Mecha fight | Beijing underground rock, 2001 |
| :---: | :---: | :---: |
| <img src="assets/director/animation-muay-thai.gif" alt="Hand-drawn Muay Thai animation" width="260" /> | <img src="assets/director/director-mecha.gif" alt="Two mechs fighting in a glass skybridge" width="260" /> | <img src="assets/director/director-punk.gif" alt="Close-up of an underground rock drummer" width="260" /> |

### 4. Where `ai-film-director` comes from: ten 45-second test films

`ai-film-director` distills its directing lessons from these ten films, which span quiet drama, worldbuilding, fights, commercials, retro cartoons, and hand-drawn animation. Each prompt spells out how events unfold step by step, and each reference image has one job: who, where, or how the object is built.

| *The Ship That Carries a City* (5 reference images) | An old man's micro-expression (only acting direction given) | Two buses, one briefcase |
| :---: | :---: | :---: |
| <img src="assets/film/film-ship-emerge.gif" alt="A whale carrying a lit town breaches the surface" width="260" /> | <img src="assets/film/film-old-couple.gif" alt="An old man's smile slowly fades" width="260" /> | <img src="assets/film/film-bus-fight.gif" alt="A struggle over a briefcase inside a double-decker bus" width="260" /> |

| An ad for a CD player that doesn't exist (4 product states) | Retro theatrical cartoon: moving a piano | Hand-drawn *Someone Upstairs* (a cross-section sets the space) |
| :---: | :---: | :---: |
| <img src="assets/film/film-cd-player.gif" alt="Exploded view of a retro portable CD player" width="260" /> | <img src="assets/film/film-piano.gif" alt="A cartoon mover's horrified face" width="260" /> | <img src="assets/film/film-upstairs.gif" alt="Four apartments in a building cross-section make noise together" width="260" /> |

*Note: These films predate the directing skills in section 3. `ai-film-director` was distilled from them, so they were not generated with the current version of the skill.*

### 5. `hyper3d-asset-workflow`: low-poly and rigging for AI-generated 3D

Bring AI-generated 3D models down to a polycount a real project can use, rig them, retarget your own motion, and verify every export in local 3D software.

| Natural-language bone chains for three coat flaps | External FBX motion on a character | Custom skeleton for a six-legged creature |
| :---: | :---: | :---: |
| <img src="assets/hyper3d/hyper3d-coat-rig.gif" alt="A long-coat character's flaps swing with their bones" width="260" /> | <img src="assets/hyper3d/hyper3d-custom-fbx.gif" alt="Uploaded FBX skeleton motion on the left, retargeted character on the right" width="260" /> | <img src="assets/hyper3d/hyper3d-hexapod-rig.gif" alt="Generating a skeleton for a hexapod from a text description" width="260" /> |

| Character high vs. low poly (same camera and lights) | Sports car high vs. low poly |
| :---: | :---: |
| <img src="assets/hyper3d/hyper3d-person-high-low.jpg" alt="Character high/low PBR comparison" width="400" /> | <img src="assets/hyper3d/hyper3d-car-high-low.jpg" alt="Car high/low PBR comparison" width="400" /> |
| 164,904 triangles → 9,042 equivalent, about 94.5% fewer | 48,564 native OBJ faces → 3,234, about 93.3% fewer |

*Note: All face counts were measured on the exported files. The rig has 61 joints, 30 of them in the fingers; the retargeted custom motion exported as one complete clip of about 10.73 seconds. This skill has verified the exported files and one web upload-retarget-export run of a custom FBX; fully automated end-to-end generation is not yet verified. See the [verification notes](skills/hyper3d-asset-workflow/核查结果.md) (Chinese).*

### 6. `color-logic`: `SIGNAL` Poster Diagnosis & Targeted Recolor

Goal: make the center soundwave the first thing viewers see. The diagnosis keeps the ink-blue and paper-white base and adds a single vermilion-orange accent on the soundwave instead of repainting the whole poster:

| Before (Blue & white base, diffuse focus) | After (Targeted vermilion soundwave, instant focal lock) |
| :---: | :---: |
| <img src="assets/color-signal-before.jpg" alt="SIGNAL original blue-white poster" width="380" /> | <img src="assets/color-signal-after.jpg" alt="SIGNAL recolored orange soundwave poster" width="380" /> |

*Note: This pair comes from a real reply by the previous version of `color-logic`; the full process is in the [case log](cases/color-logic-video-01.md). The skill outputs color diagnosis, target palettes, and edit prompts; actual image rendering is performed by an external image tool.*

## Repository Layout

```text
carl-design/
├── README.md                    # Chinese overview
├── README.en.md                 # English overview (this file)
├── README.ja.md                 # Japanese overview
├── assets/                      # README sample images, film clips, and 3D test captures
├── cases/                       # Real project logs, one file per project, appended by stage
└── skills/
    ├── carl-design/             # Router entry
    ├── color-logic/             # Color diagnosis & recoloring skill
    ├── ai-film-director/        # General directing & reference playbooks
    ├── cinematic-realism/       # Cinematic realism
    ├── animation-director/      # Animation directing
    ├── kling-anime/             # Kling hand-drawn animation directing
    ├── film-review/             # Finished-video review
    ├── hyper3d-asset-workflow/  # 3D low-poly and rigging
    ├── blender-4k-world/        # Blender 4K 3D world reconstruction & multi-machine acceleration
    ├── video-redub/             # Seed Audio 1.5 video redubbing & sound design
    └── voice-acting/            # Seed TTS 3.0 emotional & vocal tag acting
```

## Roadmap

- Keep logging new videos in `cases/`, from topic to final cut.
- Expand `ai-film-director` with more production case patterns and add more design skills (poster hierarchy, typography, motion visuals).

## License

[MIT](LICENSE)
