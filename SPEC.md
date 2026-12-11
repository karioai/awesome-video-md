# VIDEO.md Specification (v0.2)

VIDEO.md is a plain-markdown file that describes how a brand's **videos** look, move and sound: launch videos, feature videos, keynote openers and social cuts. It's written the way a motion designer would brief another motion designer, so a person or an AI agent can make a new video that belongs to the same family.

It's the motion sibling of [DESIGN.md](https://github.com/google-labs-code/design.md). DESIGN.md covers colour, type and spacing on a page. VIDEO.md covers time: pacing, easing, camera, transitions, sound and structure.

| File | Read by | Defines |
|---|---|---|
| `AGENTS.md` | Coding agents | How to build the project |
| `DESIGN.md` | Design agents | How the product looks |
| `VIDEO.md` | Video and motion agents | How the brand's videos move, cut and sound |

---

## Principles

1. **Tokens hold the numbers; prose holds the rules.** Every value lives once, in the frontmatter. The body refers to it by path (`time.char`, `ease.settle`) and never repeats it.
2. **Formats, not one video.** A brand usually has several kinds of video (a launch video, a feature walkthrough) with different rules. Each is its own entry under `formats`.
3. **Scenes are the building blocks.** Formats are sequences of scenes; scenes are where the timings live.
4. **Describe, don't advise.** A VIDEO.md describes how one brand's videos look and move. It isn't a guide to making good videos in general.

---

## Frontmatter

All keys are optional except `name`, `spec`, `color`, `time`, `ease` and `formats`. Units are fixed so they mean the same thing everywhere:

| Kind | Unit |
|---|---|
| Durations | milliseconds (`*_ms` or anything under `time`), seconds only where the key ends in `_s` |
| Sizes and positions | fractions of the frame (`0.062` = 6.2% of frame height), or `em` for type |
| Speeds | fraction of frame width per second |
| Angles | degrees (`*_deg`) |
| Easing | `linear`, a CSS `cubic-bezier(x1, y1, x2, y2)` string, or `{ type: spring, stiffness, damping, mass }` |
| Colour | hex; elsewhere, refer to colours by token name |

```yaml
---
name: Acme
spec: video.md/0.2
summary: One line describing the video language.

color:            # named colours, referenced everywhere else by name
  black: "#000000"
  ink: "#ffffff"

type:             # named type styles
  title: { family: "Brand Mono", substitute: "JetBrains Mono", weight: 400, case: upper,
           cap_height: 0.06, tracking: 0em, color: ink }
  title_plain: { inherits: title, scale: 0.85 }

time:             # named durations (ms)
  char: 90
  hold: 1200

ease:             # named curves
  ambient: linear
  settle: "cubic-bezier(0.27, 0.99, 0, 1)"
  stack: { type: spring, stiffness: 261, damping: 22, mass: 1 }

camera:           # named camera behaviours
  drift: { speed: 0.033, zoom_max: 0.03, roll_max_deg: 2, ease: ambient }

layout:
  anchor: center
  title_safe: 0.9

formats:          # one entry per kind of video
  launch:
    aspect: "2:1"
    size: [1920, 960]
    fps: 60
    duration_s: 30
    palette: [black, ink]          # colour tokens this format may use
    shot_s: [4, 6.5]
    cuts: on_beat                  # on_beat | on_phrase | free
    tempo_bpm: 108
    loudness_lufs: -25
---
```

Add any other named group a style needs (for example `cursor_block`). Keep the rule: values here, references in the body.

## Body

Use these sections, in this order. They mirror DESIGN.md's nine, with time-based equivalents:

| # | Section | Contents |
|---|---|---|
| 1 | **Atmosphere** | The mood and the video-making philosophy. |
| 2 | **Colour & Light** | Colour tokens and their roles; how light and contrast are used. |
| 3 | **Typography in Motion** | Type styles and how words arrive, sit and leave. |
| 4 | **Motion & Easing** | Curves and durations, by role. |
| 5 | **Camera & Depth** | Camera moves, how the product sits in space, focus. |
| 6 | **Scenes** | Lettered building blocks (A, B, C…), each using token references. |
| 7 | **Do's and Don'ts** | Guardrails and anti-patterns. |
| 8 | **Formats & Aspect Ratios** | Each kind of video, its sound, and how the style adapts to other aspect ratios. |
| 9 | **Agent Prompt Guide** | A quick token reference and a ready-to-use prompt. |

Leave a section out rather than padding it.

End the file with a rule and one line naming the brand videos the values were measured from:

```markdown
---

Source videos: [Video title](https://…) (Mon YYYY) · [Video title](https://…) (Mon YYYY)
```

## What a VIDEO.md must not contain

- Brand logos, wordmarks or mascots, or instructions for recreating them.
- Footage, frames or audio taken from the brand's videos.
- Proprietary font files. Name the family and give an open substitute.
- Claims that the brand made or endorsed the file.

A VIDEO.md describes a **style**. Videos made with it should star **your** product, not the brand's.
