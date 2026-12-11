---
name: Apple
spec: video.md/0.2
summary: One idea per shot. Hero renders of the product turn and settle on pure black or soft white, cut fast against short centred headlines that arrive a word at a time, close up and keep slowly shrinking. Music only, no narrator. Every video ends on the product's name, then the mark, then five seconds of black.

color:
  black: "#000000"                 # dark ground
  light: "#f5f4f7"                 # light ground (measured #f3f2f5 to #f6f6f6)
  ink: "#ffffff"                   # headline on black
  ink-light: "#000000"             # headline on the light ground
  dim: "#a1a1a1"                   # the unlit part of a headline as light sweeps across it
  legal: "#6e6e6e"                 # fine print on black
  legal-light: "#a8a8a8"           # fine print on the light ground
  accent-violet: "#3a2e85"         # one measured product accent (a tablet): deep end
  accent-indigo: "#4827c7"
  accent-periwinkle: "#6383ff"     # light end
  accent-teal: "#a9dadc"           # another (a laptop): headline and mark in teal
  glow-teal: "#071316"             # its soft halo on black

gradient:
  accent: [accent-periwinkle, accent-indigo, accent-violet]   # fills the one highlighted word; slides slowly along it

type:
  headline:
    family: "SF Pro Display"
    substitute: "Inter"
    weight: 600
    case: sentence
    cap_height: [0.057, 0.069]     # fraction of frame height; ~0.066 on black, ~0.057 on the light ground
    tracking: 0em
    color: [ink, ink-light]        # by ground
    lines: 1                       # two only when a phrase won't fit
  name:
    inherits: headline
    cap_height: 0.07               # the product's name lockup at the start and end
  legal:
    family: "SF Pro Text"
    substitute: "Inter"
    weight: 400
    line_height: 0.022             # fraction of frame height, ascender to descender
    color: [legal, legal-light]
    position: bottom               # centred, its last line at about 0.95 of frame height

headline:                          # how a headline moves
  build: word                      # words arrive one at a time, left to right
  word_stagger_ms: [100, 200]
  gap_from: 3.5                    # a new word lands this many times its final gap away, then closes up
  gap_close_ms: 500
  scale_from: 1.8                  # the alternative entrance: the whole line starts this big and settles
  scale_in_ms: [330, 770]
  hold_shrink: [0.03, 0.06]        # while it holds, the line keeps shrinking: fraction of its size per second
  sweep_ms: [700, 1000]            # on black: light travels across the words from left to right
  exit_ms: 200                     # shrinks to ~0.9 and fades
  hold_ms: [1150, 2550]            # each headline card on screen (median 1800)
  center_y: 0.5

time:                              # milliseconds
  name_hold: [1300, 2000]          # product name lockup near the end
  mark_hold: [1000, 7400]          # the mark alone after it
  end_black: 5000                  # black after the mark, in 5 of 6 videos

ease:
  settle: "cubic-bezier(0.13, 0.88, 0.58, 0.97)"   # a headline scaling down into place
  close: "cubic-bezier(0, 0.79, 0.46, 0.87)"       # word gaps closing up
  drift: linear                                    # product turns and slow pull-backs

camera:
  drift:
    speed: [0.015, 0.066]          # fraction of frame width per second (median 0.03)
    zoom_rate: 0.09                # median scale change per second; most shots pull back
    ease: drift
  still: never                     # the product is always turning, rising or easing back

product:
  ground: [black, light]           # one main ground per video
  other_ground_share: [0.06, 0.14] # light-ground videos cut to black this share of the time; black-ground videos stay black
  framing: centred hero, fills a third to a half of the frame, soft contact shadow on the light ground
  macro: true                      # tight details (a lens, a port, a hinge) between wide hero shots
  screens: full colour             # the product's screen shows real, colourful content

layout:
  anchor: center
  mark_height: 0.155               # the brand mark alone, fraction of frame height (0.134 to 0.17)
  mark_center_y: 0.48

legibility:
  min_text: 0.022                  # the legal line

sound:
  voiceover: none
  music: "one produced track"
  open_below_db: [7, 10]           # in 4 of 6, the first 5s sit this far below the middle of the video; the other 2 open at full level
  tempo_bpm: [85, 125]
  loudness_lufs: [-16, -15]
  true_peak_dbfs: [-2.0, -1.3]
  cuts: accents                    # many cuts land on beats and hits in the track, not every one

formats:
  launch:
    aspect: "16:9"
    size: [1920, 1080]
    fps: 30
    duration_s: [55, 90]           # median 64
    shot_s: [1.0, 2.9]             # median 1.8
    headline_cards: [6, 12]
    loudness_lufs: -15.5
---

# Apple: VIDEO.md

> Not affiliated with or endorsed by Apple. Apple's name, logo and fonts belong to Apple.

Values in `code` refer to the tokens above.

## 1. Atmosphere

Confident and spare. Each shot says one thing, either by showing the product or by stating a short claim, and never both at length. The product is a flawless render turning in empty space. The words are few, large and centred, and the music carries the energy. It moves quickly, but nothing feels rushed, because every element arrives smoothly and keeps easing after it lands.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.black` | #000000 | Dark ground: the "Pro" products |
| `color.light` | #f5f4f7 | Light ground: everyday products |
| `color.ink` / `color.ink-light` | #ffffff / #000000 | Headlines, by ground |
| `color.dim` | #a1a1a1 | Unlit words while light sweeps across a headline |
| `color.legal` / `color.legal-light` | #6e6e6e / #a8a8a8 | Fine print, by ground |
| `gradient.accent` | #6383ff → #4827c7 → #3a2e85 | Measured accent from a tablet video |
| `color.accent-teal` + `color.glow-teal` | #a9dadc on #071316 | Measured accent from a laptop video |

- A video has one main ground (`product.ground`): black for the products positioned as professional, soft white for the rest. Black-ground videos stay black. Light-ground videos cut to black for `product.other_ground_share` of their running time, always for a reason: a dark opening reveal, or one feature segment (the assistant, the display) set apart from the rest.
- Colour comes from the product: its finish, its screen, and one accent taken from the product's own colour. The accent fills a single word in a headline (`gradient.accent`), tints the name lockup and the final mark, or gives white type a soft halo on black (`color.glow-teal`).
- On black, light does the work: rim light along an edge, a beam from above, a glow behind a chip. On white, a soft contact shadow under the product and nothing else.

## 3. Typography in Motion

- **One headline per card** (`type.headline`): sentence case, semibold, one line, centred in the frame (`layout.anchor`, `headline.center_y`). Short, often a fragment ("Thin. Light. Ultraportable."). The full stop is used for rhythm.
- **Words arrive one at a time** (`headline.build`), `headline.word_stagger_ms` apart. Each lands `headline.gap_from` times its final gap away from the word before, and the gaps close up over `headline.gap_close_ms` on `ease.close` while the line re-centres.
- **Or the whole line drops in** from `headline.scale_from` times its size, settling over `headline.scale_in_ms` on `ease.settle`.
- **On black, light sweeps across the words** left to right over `headline.sweep_ms`: words start in `color.dim` and brighten to `color.ink` as it passes.
- **It never stops moving.** While it holds, the line keeps shrinking by `headline.hold_shrink` per second. It leaves by shrinking slightly and fading over `headline.exit_ms`, or on a hard cut.
- **One accent word** may be filled with `gradient.accent`, which slides slowly along the word while it holds.
- **Fine print** (`type.legal`) sits centred at the bottom under any claim that needs it, and fades with its card. It's the smallest text on screen (`legibility.min_text`).
- A product may bring its own display treatment for its name (a wide, heavy face; letters in chrome). That belongs to the product, not to the system.

## 4. Motion & Easing

| Use | Curve | Duration |
|---|---|---|
| Headline scaling into place | `ease.settle` | `headline.scale_in_ms` |
| Word gaps closing | `ease.close` | `headline.gap_close_ms` |
| Headline holding | linear shrink | `headline.hold_shrink` per second |
| Light sweep on black | linear | `headline.sweep_ms` |
| Product turning, rising, pulling back | `ease.drift` (linear) | the whole shot |
| Headline leaving | shrink to ~0.9 and fade | `headline.exit_ms` |
| Shot to shot | hard cut | 1 frame |

Entrances decelerate hard and then keep creeping; nothing comes to a dead stop on screen.

## 5. Camera & Depth

- **The product is always moving** (`camera.still`): a slow turn, a rise into frame, or most often a gentle pull-back, at `camera.drift.speed` and about `camera.drift.zoom_rate` of scale per second.
- **Hero shots** frame the product centred, filling a third to half of the frame, with clean empty ground around it (`product.framing`).
- **Macro shots** go tight on one detail, a lens or a port or a hinge, with shallow focus (`product.macro`), and alternate with the hero shots.
- **Screens are full colour** (`product.screens`), showing real content: photos, video, apps. On a white ground the screen is often the only strong colour in frame.
- Hands appear when the product is handheld: one or two, holding, opening or tapping it, cropped at the wrist.

## 6. Scenes

**A. Name open**
The product's name lockup in `type.name`, centred on the ground, sometimes building letter by letter, or a hero reveal out of darkness (a beam of light, a silhouette catching rim light). 1 to 4s.

**B. Hero turn**
The product alone, centred, turning or rising slowly (`camera.drift`). 1 to 3s.

**C. Macro detail**
Tight on one feature with shallow focus, moving slowly. Often cut together in a quick run of two or three.

**D. Headline card**
Ground only, one headline building in by word (`headline.build`) or dropping in (`headline.scale_from`), holding `headline.hold_ms` while it shrinks, then cut. Fine print below if needed. Usually right before or after the shot that proves it.

**E. Headline over product**
The same headline behaviour set over a darkened product shot or beside the product, when the claim and the picture are one idea.

**F. Screen moment**
The product's screen filling much of the frame, or the device held in hands, showing the feature in full colour.

**G. Closing line**
A last headline that sums up the video, often a pun or a twist on the product's name, with an accent word.

**H. End**
The name lockup again for `time.name_hold`, a hard cut to the mark alone (`layout.mark_height`, centred at `layout.mark_center_y`) in the product's accent or the ink colour for `time.mark_hold`, with fine print below, then `time.end_black` of black.

## 7. Do's and Don'ts

**Do**
- Say one thing per shot.
- Keep headlines to one short line, centred, in sentence case.
- Build headlines a word at a time or scale them down into place, then keep them shrinking.
- Keep the product moving in every shot.
- Pick one main ground, black or soft white. On the light ground, keep black for a dark opening reveal or one feature segment.
- Let colour come from the product itself.
- End on the name, then the mark, then black.

**Don't**
- Put more than one headline on screen at once, or set a paragraph.
- Fade or slide headlines in from off-screen; they build or settle in place.
- Use a narrator or on-screen presenter.
- Add borders, boxes, icons or labels around headlines.
- Switch grounds back and forth, or put a light section into a black-ground video.
- Use stock gradients or colour that doesn't come from the product.
- Let anything stop dead on screen.
- Use Apple's logo, product names, renders or fonts.

## 8. Formats & Aspect Ratios

**Launch video** (`formats.launch`): 16:9 at 30fps, 55 to 90s. Shots of `formats.launch.shot_s`, hard cuts throughout, `formats.launch.headline_cards` headline cards spread through the video. Opens on the name or a hero reveal (scene A), alternates hero, macro and screen shots with headline cards (scenes B to F), and ends on the closing line and the end sequence (scenes G and H).

**Sound** (`sound`)
- One produced music track (`sound.music`), no voiceover (`sound.voiceover`). Most open quietly, `sound.open_below_db` below the middle of the video, and build; some start at full level.
- Mixed loud and clean: `sound.loudness_lufs` integrated, peaks at `sound.true_peak_dbfs`.
- Tempo around `sound.tempo_bpm`. Many cuts land on beats and hits in the track (`sound.cuts`), especially at the start of a new section.
- The music ends with the mark; the final black is silent or carries the last ring of the track.

**Aspect ratios**
These references are 16:9. Headlines and the mark stay centred; headline size is set by `type.headline.cap_height` against frame height.

## 9. Agent Prompt Guide

**Quick reference**
- One main ground per video: `#000000` or `#f5f4f7`; ink `#ffffff` or `#000000`; light-ground videos cut to black for one segment
- Headlines: one short line, centred, semibold Inter, capitals about 6% of frame height
- Words land 100 to 200ms apart with wide gaps that close over 500ms, or the line drops in from 1.8x and settles; then it keeps shrinking 3 to 6% a second
- On black, light sweeps across the words left to right
- Product renders always turning or pulling back slowly; hard cuts every 1 to 3s
- One accent word in the product's own colour
- End: name lockup, the mark alone, then 5s of black
- Music only, no voiceover, about -15.5 LUFS

**Prompt**

> Read VIDEO.md and make a launch video for [product], following `formats.launch`. Ground: [black | light]. The product's accent colour: [colour]. Headlines, in order: [6 to 12 short lines, accent word marked]. The shot that proves each one: [product shot or screen].

---

Source videos: [iPhone 18 Pro: The ultimate performance and camera of any iPhone, with exceptional battery life.](https://www.youtube.com/watch?v=DDnNc60onT4) (Sep 2026) · [iPhone Duo: The largest display of any iPhone. Foldable. Posable. And durable.](https://www.youtube.com/watch?v=bxSGfpoFP30) (Sep 2026) · [New Apple Watch Series 12: The most accurate heart rate sensing in a wearable](https://www.youtube.com/watch?v=YUPRm0vJAtA) (Sep 2026) · [The new Apple TV 4K: The ultimate cinematic experience.](https://www.youtube.com/watch?v=bNdmGYamiWM) (Oct 2026) · [The new iPad mini: Thinner. Lighter. Ultraportable.](https://www.youtube.com/watch?v=3pQYJ_Um7YI) (Oct 2026) · [The new MacBook Pro with M6 delivers blazing-fast performance and up to 24 hours of battery life.](https://www.youtube.com/watch?v=vT-o5hh1cVc) (Oct 2026)
