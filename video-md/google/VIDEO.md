---
name: Google
spec: video.md/0.2
summary: Real footage, with the act of asking laid over it. A frosted glass search pill draws itself on with a streak of light and a question types into it. The answer then scrolls past as large lines over the footage, the line in focus lit by a soft rainbow gradient while the others fade back and blur. Light trails follow motion, phone clips sit as cards on white, and a short closing line gives way to white and the mark spinning in.

color:
  white: "#ffffff"                 # ground for phone-clip cards and the end mark
  type: "#ffffff"                  # all type over footage
  dim: 0.35                        # opacity of the lines out of focus
  glass: "rgba(40, 44, 52, 0.40)"  # search pill fill: translucent grey over footage
  halo: "#ffffff"                  # soft glow around the pill and lit type
  # Spectrum: the gradient on lit words, the pill's edge and light trails.
  # Medians of bright, saturated glyph pixels across 13 frames, by hue.
  spectrum-red: "#e99286"
  spectrum-orange: "#e1b17b"
  spectrum-yellow: "#e8d174"
  spectrum-green: "#8ff4c9"
  spectrum-blue: "#7cbce6"
  spectrum-pink: "#dd95a0"

gradient:
  spectrum: [spectrum-red, spectrum-orange, spectrum-yellow, spectrum-green, spectrum-blue, spectrum-pink]

type:
  family: "Google Sans"
  substitute: "Figtree"
  weight: 400
  case: [sentence, lower]           # queries are lower case, as typed
  query:
    cap_height: 0.048              # text inside the pill, fraction of frame height
    color: type
  answer:
    cap_height: 0.10               # the large scrolling lines
    line_pitch: 0.27               # baseline to baseline; neighbours sit well apart
    color: type                    # the focus line takes gradient.spectrum and a halo
  caption:
    cap_height: [0.045, 0.05]      # short centred sentences and the closing line
    color: type

pill:
  width: 0.80                      # fraction of frame width
  height: 0.163                    # fraction of frame height; fully rounded ends
  center_y: [0.48, 0.52]           # across the middle of the frame, over the footage
  mark_height: 0.097               # the mark at its left end
  draw_on_ms: 500                  # a light streak shoots out sideways, then the pill forms round it
  typing_cps: 17                   # characters per second, with a caret
  fresh_glow: true                 # the last few letters typed carry the spectrum, then settle to white

answer:
  lines_visible: [3, 4]            # focus line plus neighbours above and below, cut by the frame edge
  step_s: [1.4, 1.8]               # time each line stays in focus
  step_ms: 150                     # the scroll to the next line smears with motion blur
  neighbour_blur: true

trail:                             # light drawn onto footage
  stroke: white core, spectrum tail
  draw_ms: [500, 800]

cards:
  height: 0.89                     # vertical phone clips as cards on white, fraction of frame height
  ground: white

endcard:
  closing_line: caption            # two or three words over a held wide ("Search on.")
  closing_hold_s: [1.5, 3.0]
  mark_spin_ms: 400                # the mark spins in out of a blurred ring
  mark_height: 0.16
  mark_hold_s: [2.5, 3.0]

sound:
  voiceover: none
  music: "one produced track"
  loudness_lufs: [-19.1, -8.3]

formats:
  campaign:
    aspect: "16:9"
    size: [1920, 1080]
    fps: [24, 30]
    duration_s: [27, 180]
---

# Google: VIDEO.md

> Not affiliated with or endorsed by Google. Google's name, mark, products and fonts belong to Google.

Values in `code` refer to the tokens above.

## 1. Atmosphere

Curious and warm. The footage is real life (people playing, cheering, trying, crying), and the graphics are the act of asking about it. A question appears, it's answered, and the answer turns into the next shot. The graphics are light, literally: frosted glass, glowing edges, type lit by a soft rainbow. They sit over the picture without covering it, then clear away.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.type` | #ffffff | Every word over footage |
| `color.glass` | grey at 40% | The search pill's fill |
| `color.halo` | #ffffff | Soft glow around the pill and lit words |
| `gradient.spectrum` | `color.spectrum-red` #e99286 → `color.spectrum-orange` #e1b17b → `color.spectrum-yellow` #e8d174 → `color.spectrum-green` #8ff4c9 → `color.spectrum-blue` #7cbce6 → `color.spectrum-pink` #dd95a0 | Lit words, the pill's edge, light trails |
| `color.white` | #ffffff | Ground for phone-clip cards and the end mark |

- **Colour comes from the footage.** The graphics add white, translucent grey and one pastel spectrum.
- **The spectrum is light, not paint.** It runs across a word or along an edge with a soft glow, and always on something that's active: the line being read, the letters just typed, the pill as it forms, a trail following motion.
- **Out of focus means dim.** Lines that aren't being read drop to `color.dim` and blur.

## 3. Typography in Motion

- **One family, regular weight** (`type.family`, `type.weight`; `type.substitute` where it isn't available). Queries are lower case, exactly as typed; answers and captions are in sentence case (`type.case`).
- **The pill** is `pill.width` of the frame and `pill.height` tall, centred across the middle (`pill.center_y`), with the mark at its left end (`pill.mark_height`).
- **The query** (`type.query`) types into the pill at `pill.typing_cps` with a caret. The last few letters glow in the spectrum, then settle to white (`pill.fresh_glow`).
- **The answer** (`type.answer`) is large, with capitals at 10% of frame height. It runs as a vertical list over the footage: the focus line is lit with `gradient.spectrum` and a halo, and the lines above and below are dimmed, blurred (`answer.neighbour_blur`) and cut by the frame edge (`answer.lines_visible`). Every `answer.step_s` the list scrolls up one line, smeared by motion blur over `answer.step_ms`.
- **Captions** (`type.caption`) are small and centred, built one word at a time. A key phrase is lit in the spectrum ("This year, there were `moments`").
- **The closing line** is two or three words ("Search on.", "Ask more with Google Search.") over a held wide, with the product name lit.

## 4. Motion & Easing

| Use | How | Duration |
|---|---|---|
| Pill appearing | light streak out sideways, pill forms round it | `pill.draw_on_ms` |
| Typing | per character, with a caret | `pill.typing_cps` |
| Answer list stepping | scroll up one line, motion blur | `answer.step_ms` |
| Light trail | drawn along the motion, spectrum tail | `trail.draw_ms` |
| Shot to shot | hard cut | 1 frame |
| End mark | spins in out of a blurred ring | `endcard.mark_spin_ms` |

The graphics react to the footage. A trail follows the ball, a pill lands in empty sky, and the answer scrolls in time with the cuts underneath.

## 5. Camera & Depth

- **Full-bleed footage.** Handheld and long-lens sports and life shots, cut fast.
- **Phone clips go on white.** Vertical clips sit as cards `cards.height` tall, centred on `cards.ground`, cutting in among the full-bleed shots.
- **Graphics stay flat** and parallel to the screen. Depth comes from glow and blur, not perspective.

## 6. Scenes

**A. Open**
Footage, with a small caption built word by word, key phrase lit.

**B. Ask**
The pill draws on over a shot (`pill`), the mark appears at its left end and the question types itself out. It may hold across one or two cuts.

**C. Answer**
The answer list scrolls over a run of shots (`answer`), one lit line at a time. It sometimes cuts to the answer page itself, on white.

**D. Follow**
A light trail draws along the action (`trail`): a white core with a spectrum tail (`trail.stroke`). Or a scan frame closes round the subject.

**E. Phone clips**
Vertical clips as cards on white (`cards`), between full-bleed shots.

**F. Close**
A held wide with the closing line (`endcard.closing_line`) for `endcard.closing_hold_s`, then a cut to white and the mark spinning in, `endcard.mark_height` tall, held `endcard.mark_hold_s`.

## 7. Do's and Don'ts

**Do**
- Show real footage and lay the asking over it: a typed question, then the answer.
- Draw the pill on with light and type the query in lower case.
- Light only what's active with the spectrum; dim and blur the rest.
- Let the answer scroll in step with the cuts.
- Put vertical clips on white as cards.
- End on a two- or three-word line, then the mark on white.

**Don't**
- Use solid colour panels, boxes or lower thirds.
- Paint type in flat brand colours; the spectrum is a glow.
- Fly or bounce type in; it types, builds word by word or scrolls.
- Cover the subject with the pill or the answer.
- Add a voiceover.
- Use Google's mark, logo colours, products or fonts.

## 8. Formats & Aspect Ratios

**Campaign** (`formats.campaign`): 16:9 at 24 or 30fps, 27 seconds to 3 minutes. Open (A), then one or more rounds of ask and answer (B, C), with follows and phone clips between them (D, E), ending on the close (F).

**Sound** (`sound`)
- One produced track (`sound.music`), no voiceover (`sound.voiceover`).
- Integrated loudness varies widely across the set (`sound.loudness_lufs`).

**Aspect ratios**
These references are 16:9. The pill stays at `pill.width` of the frame, and type is sized by cap height against frame height.

## 9. Agent Prompt Guide

**Quick reference**
- Real footage, hard cuts; graphics are white, translucent glass and a pastel spectrum glow
- Search pill 80% of frame width, 16% tall, frosted grey, drawn on with a light streak in 0.5s; lower-case query types at 17 characters a second
- Answer as a scrolling list over footage: capitals at 10% of frame height, focus line lit with the spectrum, neighbours dimmed and blurred, a step every 1.4 to 1.8s
- Light trails follow motion; vertical clips sit as cards on white
- Close: a two- or three-word line over a held wide, then the mark spins in on white
- Music only

**Prompt**

> Read VIDEO.md and make a campaign video for [product], following `formats.campaign`. Footage: [shots]. The question: [lower-case query]. The answer, line by line: [4 to 6 short lines]. Closing line: [two or three words]. Mark: [your mark].

---

Source videos: [2026 — Year in Search](https://www.youtube.com/watch?v=iBSXzLx78f4) (Dec 2026) · [Meet the Gemini agent in Google Workspace](https://www.youtube.com/watch?v=PuNNzJUFQGs) (Dec 2026) · [Nano Banana 3 has arrived in Google Pics](https://www.youtube.com/watch?v=P8LZhFWtxlw) (Dec 2026) · [How many ways can you kick a ball?](https://www.youtube.com/watch?v=MfDYRK1pAvA) (Jun 2026) · [The most searched sport](https://www.youtube.com/watch?v=gPx12V4yiIk) (Jun 2026)
