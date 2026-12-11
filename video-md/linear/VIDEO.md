---
name: Linear
spec: video.md/0.2
summary: Greyscale and unhurried. Product panels float in near-black 3D space, the camera never stops drifting, focus picks out the one thing that's happening, and the product shows what it does without being explained.
references:
  - "Introducing Linear Releases (2026): https://www.youtube.com/watch?v=6dIwFoQ0eVg"
  - "Linear Asks: https://www.youtube.com/watch?v=jZvZfBl3VOw"

color:
  black: "#000000"
  scene: "#050505"
  surface: "#121212"
  line: "#939393"
  ink: "#fcfcfc"
  ink-soft: "#d7d8e3"
  accent: "#5e6ad2"
  navy-top: "#0a0a17"
  navy-bottom: "#04040d"
  glow-purple: "#291d47"
  glow-purple-peak: "#3f204f"
  glow-teal: "#074556"
  glow-teal-peak: "#0d4b5e"

type:
  title:
    family: "Linear Mono"
    substitute: "JetBrains Mono"
    weight: 400
    case: upper
    cap_height: 0.062              # fraction of frame height (59px on a 960px-tall frame)
    tracking: 0em                  # plain monospace spacing, ~0.6em per character
    color: ink
  title_plain:
    inherits: title
    scale: 0.85
  url:
    inherits: title
    cap_height: 0.045
    tracking: 0.15em
    color: ink-soft
  ui:
    family: "Linear Text"
    substitute: "Inter"
    weight: 400

cursor_block:                      # typing cursor
  width: 0.57em
  height: 1.13em
  gap: 1ch                         # one empty character cell between the text and the cursor
  color: ink
  blink: false

cursor_disc:                       # pointer in UI walkthroughs
  diameter: 0.13                   # fraction of frame height
  color: ink
  softness: high

message:
  scale_from: 0.88

time:                              # milliseconds
  char: 90
  cursor_lead: 250
  hold: 1200
  title_fade: 1200
  end_fade: 2000
  black_before_logo: 300
  cursor_settle: 900
  cursor_travel: 700
  message_in: 650

ease:
  ambient: linear
  pullback: "cubic-bezier(0.29, 0.23, 0.13, 1)"
  settle: "cubic-bezier(0.27, 0.99, 0, 1)"
  travel: "cubic-bezier(0.75, 0, 0.54, 1)"
  stack: { type: spring, stiffness: 261, damping: 22, mass: 1 }

camera:
  drift:
    speed: 0.033                   # fraction of frame width per second
    zoom_max: 0.03                 # over the whole shot
    roll_max_deg: 2
    ease: ambient
  pullback:
    zoom: [0.20, 0.37]             # zoom-out over the whole move
    roll_max_deg: 15
    duration_ms: 7000
    cut_at: [0.2, 0.6]             # fraction of the move shown before the cut
    ease: pullback
  depth_of_field:
    aperture: 0.7                  # subtle: blur px per 100px of depth off the focus plane; the subject stays crisp
    focus: follows_event           # the focus plane sits on whatever is happening; everything else falls soft
    rack_ms: 700                   # focus moves on ease.travel
    never_rack_to_empty: true      # the focus plane always has the subject on it
  locked_off: never
  roll_at_rest_deg: 0              # rows and columns run level; roll only drifts within camera.drift.roll_max_deg

panels:                            # the product's UI, floating in 3D
  lean: back                       # top edge further from the camera than the bottom: the panel faces up at the viewer
  stack: up_right                  # each panel further back steps up and to the right
  bleed: full                      # the UI fills the frame and runs off every edge; no empty border
  background_dim: 0.6              # opacity floor for content that isn't the event: still readable

legibility:
  min_text_px: 24                  # smallest text on screen, at 1080 tall, after perspective
  event_contrast: ink_on_surface   # the event is the brightest thing in frame

layout:
  anchor: center                   # titles, logo and URL sit dead centre
  logo_width: 0.21                 # fraction of frame width
  title_safe: 0.9

formats:
  launch:
    aspect: "2:1"
    size: [1920, 960]
    fps: 60
    duration_s: 30
    palette: [black, scene, surface, line, ink]
    shot_s: [4, 6.5]
    cuts: on_beat
    tempo_bpm: 108
    loudness_lufs: -25
  feature:
    aspect: "16:9"
    size: [1920, 1080]
    fps: 60
    duration_s: [60, 120]
    palette: [scene, surface, ink-soft, accent, glow-purple, glow-teal, navy-top, navy-bottom]
    sequence_s: [15, 30]
    cuts: on_beat
    tempo_bpm: 83
    loudness_lufs: -18
---

# Linear: VIDEO.md

> Not affiliated with or endorsed by Linear. Linear's name, logo and fonts belong to Linear.

Values in `code` refer to the tokens above.

## 1. Atmosphere

Quiet machinery. Linear's videos are near-black, greyscale and unhurried. The product floats in 3D space as dark panels, the camera is always moving, and focus picks out the one thing that's happening. The product does the explaining: words are limited to short typed titles, and every shot shows something in the product change. The mood is calm and precise, closer to watching a system work than to an advert.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.black` | #000000 | Title cards and logo card |
| `color.scene` | #050505 | 3D space behind the panels |
| `color.surface` | #121212 | Panels |
| `color.line` | #939393 | Lines, strokes and secondary UI detail |
| `color.ink` | #fcfcfc | Titles and the active element |
| `color.ink-soft` | #d7d8e3 | End-card URL |
| `color.accent` | #5e6ad2 | Tiny tags inside the UI only |
| `color.navy-top` → `color.navy-bottom` | #0a0a17 → #04040d | Feature-video end card gradient |
| `color.glow-purple` / `color.glow-teal` | #291d47 / #074556 | Feature-video edge glow (peaks #3f204f / #0d4b5e) |

- Launch videos are greyscale (`formats.launch.palette`). Colour appears only inside the product UI.
- Feature videos frame the dark UI with a soft purple and teal glow bleeding in from the frame edges.
- Light comes from contrast and focus: the active element is the brightest and sharpest thing in frame, and surrounding content sits back at `panels.background_dim`.

## 3. Typography in Motion

- **Titles** use `type.title`: uppercase monospace, centred, one line, capitals at `type.title.cap_height` of frame height. Plain titles use the smaller `type.title_plain`.
- **Titles are typed, never animated.** A `cursor_block` appears alone for `time.cursor_lead`, then characters land every `time.char`. One empty cell (`cursor_block.gap`) sits between the text and the cursor. The whole line re-centres as it grows. Hold for `time.hold`, then the text clears in a single frame and the cursor stays.
- The cursor is a solid block, taller than the capitals, and never blinks.
- **UI text** inside panels uses `type.ui` and stays readable on screen: at least `legibility.min_text_px` after perspective.
- **End-card URL** uses `type.url`: uppercase mono, widely tracked, in `color.ink-soft`.

## 4. Motion & Easing

| Use | Curve | Duration |
|---|---|---|
| Fades, drifts, anything ambient | `ease.ambient` (linear) | `time.title_fade`, `time.end_fade`, or the whole shot |
| Camera pull-back | `ease.pullback` | `camera.pullback.duration_ms`, cut early |
| Something settling on a target | `ease.settle` | `time.cursor_settle` |
| Travel between distant points | `ease.travel` | `time.cursor_travel` |
| Items making room for a new one | `ease.stack` (spring) | settles in about 400ms |
| New item appearing | fade + scale up from `message.scale_from` | `time.message_in` |
| Title cards and logo | hard cut | 1 frame |

Linear motion for everything ambient; strong ease-outs and springs only for things that respond. Moves are cut before they come to rest.

## 5. Camera & Depth

- **The camera never stops.** Every shot is either a constant-speed drift (`camera.drift`) or a long pull-back (`camera.pullback`) that is cut while still moving, somewhere in `camera.pullback.cut_at`.
- **Panels lean back and face up** at the viewer (`panels.lean`): the top edge is further away than the bottom. They're turned slightly to one side, with rows and columns running level (`camera.roll_at_rest_deg`).
- **Stacked panels step up and to the right** as they recede (`panels.stack`).
- **Full bleed** (`panels.bleed`). The UI fills the whole frame and runs off every edge, in every shot, including at the end of a pull-back. There's never an empty black border around the product.
- **Focus points.** The focus plane sits on whatever is happening and everything else falls gently soft (`camera.depth_of_field`). The blur is subtle: the subject is always crisp and nearby content stays readable. When the action moves, focus racks to it over `camera.depth_of_field.rack_ms` on `ease.travel`.

## 6. Scenes

**A. Type-on title**
Canvas `color.black`. The cursor appears, the line types on at `time.char`, holds for `time.hold`, clears in one frame. Each character gets a soft key-click.

**B. Drift**
The product's core visual in 3D, full bleed, with focus on the part that's changing. The camera moves at `camera.drift.speed` with slight zoom and roll, at constant speed. Hard cut out on a beat.

**C. Pull-back reveal**
Start close on a detail. Pull back by `camera.pullback.zoom`, still full bleed at the end of the move, with up to `camera.pullback.roll_max_deg` of roll on `ease.pullback`. Cut while it's still moving.

**D. Title hand-over**
A plain title cuts in on black, holds about 1s, then fades out over `time.title_fade` while scene C starts underneath.

**E. Cursor beat**
The `cursor_disc` enters from the frame edge and settles on a control over `time.cursor_settle` on `ease.settle`. The UI responds. Distant targets are reached over `time.cursor_travel` on `ease.travel`.

**F. Message wall**
Messages appear one by one in the centre, each fading in over `time.message_in` while scaling up from `message.scale_from`. The stack shifts up on `ease.stack`. The pace accelerates until the screen is a wall of messages, then fade to black.

**G. End card**
- **Launch:** `time.black_before_logo` of black, then the logo cuts in on a single frame at `layout.logo_width`, centred, and holds to the end. No animation: no build, fade, scale or glow. A low, quiet hit can land on the cut.
- **Feature:** the navy gradient with the URL in `type.url`, centred. Hold, then fade out over `time.end_fade`.

## 7. Do's and Don'ts

**Do**
- Keep the camera moving in every shot, and cut before big moves settle.
- Show something happening in the product in every shot.
- Keep the active element the sharpest and brightest thing in frame.
- Use linear fades and constant-speed drifts for everything ambient.
- Type titles on behind a solid block cursor.
- Keep launch videos greyscale.

**Don't**
- Move the camera over a still graphic.
- Add captions or labels to explain what's happening.
- Tilt panels so they face down, or roll the camera so rows slope.
- Shrink the product to a panel floating in an empty frame. Every shot is full bleed.
- Blur at random or so hard that nothing is sharp; never let the active element fall out of focus or let overlapping layers ghost text.
- Dim surrounding content so far it turns to grey mush.
- Blink the cursor, or animate title text any way other than typing.
- Ease fades, or let the camera come to rest on screen.
- Add colour or gradients to the launch video.
- Animate the logo in, or add a sting with a flare or swell.
- Add sound effects that don't match a moment on screen.
- Use Linear's logo, wordmark, product UI or Asks mark.

## 8. Formats & Aspect Ratios

**Launch video** (`formats.launch`): 2:1 at 60fps, about 30s. Shots of `formats.launch.shot_s`, hard cuts on the beat. A close drift on the product, a run of product moments in drifts and pull-backs, typed product name and call to action (scene A), then the logo (scene G).

**Feature video** (`formats.feature`): 16:9 at 60fps, 60–120s. Opens on the problem (scene F), shows the product mark, then walks through the UI with cursor beats (scene E) in long continuous sequences of `formats.feature.sequence_s`, joined by camera moves. Ends on the URL card (scene G).

**Sound**
- Launch: minimal electronic at about `formats.launch.tempo_bpm`, building to a peak about 70% of the way through, then falling away under the titles and logo. No voiceover. Mixed quiet, at `formats.launch.loudness_lufs`.
- Feature: a steady bed at about `formats.feature.tempo_bpm`, at `formats.feature.loudness_lufs`.
- Cuts land on the beat; typed characters get a soft key-click.
- Music: a steady, focused pulse that builds without a drop. No big hits, risers or anthemic swells.
- Sound effects are sparse and quiet, sitting under the music. Each one marks a single moment on screen: a soft tick as an item lands, a soft drop as something locks into place, a light shimmer as something lights up.
- No whooshes on slow moves. Drifts, pull-backs and long glides stay silent; a whoosh only belongs on a fast move it can match.

**Other aspect ratios**
- **16:9 launch:** keep everything centred; size titles by `type.title.cap_height` against the new frame height.
- **9:16:** size titles by width (a 12-character line fills about 80% of the frame width) and break longer titles onto two centred lines typed one after the other. Keep panels larger in frame so UI text stays readable.
- **1:1:** treat as 16:9 with a centre crop; drop titles longer than 16 characters.

## 9. Agent Prompt Guide

**Quick reference**
- Near-black space `#050505`, panels `#121212`, lines `#939393`, ink `#fcfcfc`
- Titles: uppercase JetBrains Mono, typed at 90ms per character, solid non-blinking block cursor
- Ambient motion linear; settling `cubic-bezier(0.27, 0.99, 0, 1)`; pull-back `cubic-bezier(0.29, 0.23, 0.13, 1)`
- Camera always drifting or pulling back; panels lean back and face up; subtle focus on the active element
- Hard cuts on the beat; 2:1 at 60fps for launch videos

**Prompt**

> Read VIDEO.md and make a [launch | feature] video for [product], following `formats.[launch | feature]`. Core visual: [the product's main screen, with realistic content]. Show these moments, one per shot: [what the product does].
