# Carl Design

[中文](README.md) · **English** · [日本語](README.ja.md)

```bash
npx skills add LearnPrompt/carl-design -g --skill '*' -a claude-code -a codex -y
```

An AI design and film-directing skill suite for visual and video creators: turning field-tested **color judgment, poster edits, AI film direction, reference-asset architecture, and shot verification** into reusable agent workflows.

![Frame from *The Ship That Carries a City*: a colossal whale carrying a lit town past a lighthouse](assets/film-pilot-hero.jpg)

## What Carl Design Is For

Most AI visuals go wrong before the prompt is written: nobody decided **what the viewer should see first**, or **how the physics, space, and story logic actually hold together**. The model's rendering is usually good enough.

Carl Design works on that layer:

1. **Design decisions before generation prompts**: Replace vague adjectives like "cinematic" or "premium" with concrete visual hierarchy, color roles, camera intent, and observable acting beats.
2. **One standard across stills and moving images**: `color-logic` handles focal point, color allocation, and structure-safe edits for posters, brands, and products; `ai-film-director` handles concept, reference assets, continuity, sound design, final video prompts, and review for films and commercials.
3. **Grounded in real production cases**: Every skill distills proven workflows, visual comparisons, and review checklists from real projects. Each new project is logged end to end in [`cases/`](cases/README.md), so the next similar problem starts from what actually worked.

> How it relates to `carl-content-skills`: `carl-content-skills` handles topics, articles, scripts, editing, and publishing. **Carl Design focuses strictly on visual design and filmmaking**: color, posters, art direction, directing plans, and visual QA.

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

Install a single skill:

```bash
npx skills add LearnPrompt/carl-design -g --skill color-logic -a claude-code -a codex -y
```

## Included Skills

| Skill | Best For | Core Deliverables |
| --- | --- | --- |
| [`carl-design`](skills/carl-design/SKILL.md) | Not sure which skill to use, or a project that spans color and film | Routes to the two skills below; hands topics, scripts, editing, and publishing back to `carl-content-skills` |
| [`color-logic`](skills/color-logic/SKILL.md) | Color analysis, creation, and structure-preserving recoloring for posters, brands, products, and video keyframes | Focal-point diagnosis, color role allocation with HEX targets, generation prompt or locked-structure English edit prompt |
| [`ai-film-director`](skills/ai-film-director/SKILL.md) | AI films, narrative shorts, commercials, documentaries, experimental video, animation, action, and worldbuilding | Core concept, visual research translation, minimal reference-asset plan, timed storyboard, sound direction, final video prompt, and review checklist |

## Sample Outputs

### 1. `ai-film-director`: *The Ship That Carries a City* (frames from a 45s single-generation video)

Using a five-step scale progression (teacup & pilot station → breaching whale → close-up eye → wide town-on-back silhouette → timber workshop on its back), the directing plan unifies original creature anatomy, load-bearing structures, and daily human life (temporary still-frame preview from the 45s test render):

| Whale Breaching (Pilot with Lantern) | Whale's Eye in the Rain | Lived-In Timber Town & Construction on Its Back |
| :---: | :---: | :---: |
| ![Whale breaching](assets/film-pilot-emerge.jpg) | ![Whale eye close-up](assets/film-pilot-eye.jpg) | ![Timber town on back](assets/film-pilot-town.jpg) |

*Note: Still frames show composition, lighting, and scale progression; full camera motion, dialogue, and audio-visual sync are verified on the source video.*

### 2. `color-logic`: `SIGNAL` Poster Diagnosis & Targeted Recolor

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
├── assets/                      # README preview frames and before/after visuals
├── cases/                       # Real project logs, one file per project, appended by stage
└── skills/
    ├── carl-design/             # Router entry
    ├── color-logic/             # Color diagnosis & recoloring skill
    └── ai-film-director/        # AI film directing skill & reference playbooks
```

## Roadmap

- Keep logging new videos in `cases/`, from topic to final cut.
- Expand `ai-film-director` with more production case patterns and add more design skills (poster hierarchy, typography, motion visuals).

## License

[MIT](LICENSE)
