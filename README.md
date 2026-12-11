<p align="center">
  <!-- Replace with a 3×2 grid of preview GIFs once the first videos are rendered -->
  <img src="assets/hero.gif" alt="Preview videos made from VIDEO.md files" width="100%">
</p>

<h1 align="center">Awesome VIDEO.md</h1>

<p align="center">
  The motion language of the world's best product videos, as markdown your AI agent can read.<br>
  Drop a VIDEO.md into your project, and your next launch video moves like Linear's.
</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <img src="https://img.shields.io/badge/VIDEO.md%20count-1-6e56cf" alt="VIDEO.md count">
  <img src="https://img.shields.io/github/last-commit/karioai/awesome-video-md?label=last%20update" alt="Last update">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT"></a>
</p>

---

## What is VIDEO.md?

[DESIGN.md](https://github.com/google-labs-code/design.md) gave agents a way to know how a brand **looks**. It has nothing to say about how a brand **moves**: how long a headline takes to arrive, which easing curve it uses, how fast the edit cuts, what the camera does, what the music sounds like.

VIDEO.md fills that gap for video. Each file captures one brand's video language (pacing, easing, type in motion, camera, transitions, UI treatment, sound) as tokens plus plain-English rules.

| File | Read by | Defines |
|---|---|---|
| `AGENTS.md` | Coding agents | How to build the project |
| `DESIGN.md` | Design agents | How the product looks |
| **`VIDEO.md`** | **Video and motion agents** | **How your videos move, cut and sound** |

Full format: **[SPEC.md](SPEC.md)**

## Collection

### Developer Tools

| | Style | Feel |
|---|---|---|
| <img src="video-md/linear/preview.gif" width="240"> | **[Linear](video-md/linear/VIDEO.md)**<br>[Remix in Kario →](https://www.karioai.com/app/new?q=Make%20a%20launch%20video%20for%20my%20product%20in%20the%20Linear%20style.%20Follow%20this%20VIDEO.md%20for%20the%20look%2C%20motion%20and%20pacing%3A%20https%3A%2F%2Fraw.githubusercontent.com%2Fkarioai%2Fawesome-video-md%2Fmain%2Fvideo-md%2Flinear%2FVIDEO.md%0A%0AMy%20product%3A%20) | Greyscale and unhurried. Product panels floating in 3D, a camera that never stops, focus that points, and a product that shows what it does without captions. |

**Coming next:** Vercel · Stripe · Apple keynote · Notion · Figma · Raycast · Arc · Framer · Supabase · Anthropic · OpenAI · Cursor
[Request one →](../../issues/new?template=request.yml)

> Every preview above is an **original video for a fictional product** (here, "Overlap", a scheduling tool), made in [Kario](https://karioai.com) from the VIDEO.md beside it. No brand footage, logos or assets are used.

## What's inside each VIDEO.md

| # | Section | Captures |
|---|---|---|
| | Tokens (frontmatter) | Colours, type, durations, easing curves and springs, camera, depth, layout, and each format's size, tempo and pacing |
| 1 | Atmosphere | The mood and philosophy |
| 2 | Colour & Light | Palette, roles, contrast |
| 3 | Typography in Motion | How words arrive, sit and leave |
| 4 | Motion & Easing | Curves and durations by role |
| 5 | Camera & Depth | Camera moves, panels in space, focus |
| 6 | Scenes | Reusable building blocks |
| 7 | Do's and Don'ts | Guardrails |
| 8 | Formats & Aspect Ratios | Kinds of video, sound, other ratios |
| 9 | Agent Prompt Guide | Quick reference and a ready-made prompt |

Each folder contains:

| File | What it is |
|---|---|
| `VIDEO.md` | The video language |
| `MEASUREMENTS.md` | Reference timings taken from the videos |
| `preview.gif` / `preview.mp4` | A short original video made from it |

## How to use

### With Kario (one click)

Click **Remix in Kario** on any style. Kario opens with the prompt and that style's VIDEO.md already filled in; add a line about your product and send. You get an editable motion-graphics video in that style. Every scene, layer and keyframe stays editable.

**[▶ Remix the Linear style in Kario](https://www.karioai.com/app/new?q=Make%20a%20launch%20video%20for%20my%20product%20in%20the%20Linear%20style.%20Follow%20this%20VIDEO.md%20for%20the%20look%2C%20motion%20and%20pacing%3A%20https%3A%2F%2Fraw.githubusercontent.com%2Fkarioai%2Fawesome-video-md%2Fmain%2Fvideo-md%2Flinear%2FVIDEO.md%0A%0AMy%20product%3A%20)**

### With any agent

1. Copy a `VIDEO.md` into your project.
2. Tell your agent to use it:

```
Read VIDEO.md and make a launch video for our product, following formats.launch.
Our product: [one-line description]. Key features: [1], [2], [3].
```

The tokens are tool-neutral: `cubic-bezier()` curves, millisecond durations and hex colours work in Remotion, Motion Canvas, CSS and GSAP, After Effects, Lottie and Kario.

### Combine with DESIGN.md

Use your own **DESIGN.md** for colours and type, and a **VIDEO.md** for motion. Tell your agent: *"Use our DESIGN.md for the look and video-md/linear/VIDEO.md for pacing, easing and camera."*

## Contributing

- **Request a style:** [open an issue](../../issues/new?template=request.yml) with links to 2–3 public videos.
- **Improve a file:** check its values against the reference videos and fix what's off.
- **Add a style:** follow [SPEC.md](SPEC.md) and [CONTRIBUTING.md](CONTRIBUTING.md). Please open an issue first.

## License & disclaimer

MIT. These files describe publicly visible video styles for reference. They are not official, and the brands named have not made or endorsed them. All brand names, logos, footage, artwork and proprietary fonts belong to their owners and are not included. Use VIDEO.md files to make original videos for your own products, not to imitate or impersonate another brand.

---

<p align="center">Made by <a href="https://karioai.com">Kario</a>, the AI motion graphics editor.</p>
