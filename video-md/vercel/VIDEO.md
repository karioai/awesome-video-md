---
name: Vercel
spec: video.md/0.2
summary: White on pure black and nothing else. Lower-case mono typed with a blinking block cursor, small labels in hairline boxes, black-and-white footage broken up by fields of pixel glyphs, and a presenter who talks you through the product. Every video ends on a mark on black.
references:
  - "eve: AI agents without the plumbing (Aug 2026): https://www.youtube.com/watch?v=325V6ziaTmA"
  - "Shopify and Vercel are rebuilding Hydrogen for faster storefronts (Aug 2026): https://www.youtube.com/watch?v=sKA_48hcj_k"
  - "v0 for AI Apps | Demo (Jan 2026): https://www.youtube.com/watch?v=ey2XShILsx0"
  - "Ship Week 2026 London (Jun 2026): https://www.youtube.com/watch?v=YbzBt--HSOE"
  - "Ship 26 registration is now open (May 2026): https://www.youtube.com/watch?v=xTVNUkr8Td4"

color:
  black: "#000000"
  ink: "#ffffff"
  dim: "#565656"                   # earlier lines, comments, secondary labels
  dim-far: "#3c3c3c"               # lines pushed further back
  line: "#737373"                  # hairline borders on label boxes

type:
  statement:
    family: "Geist"
    substitute: "Inter"
    weight: 400
    case: sentence
    cap_height: 0.062              # fraction of frame height
    color: ink
  caption:
    inherits: statement
    cap_height: 0.046
  line:
    family: "Geist Mono"
    substitute: "JetBrains Mono"
    weight: 400
    case: lower
    cap_height: 0.048
    color: ink
  command:
    inherits: line
    cap_height: 0.031
  label:
    inherits: line
    cap_height: 0.026
  label_large:
    inherits: line
    cap_height: 0.05               # a single label filling the middle of the frame
  lower_third:
    family: "Geist"
    substitute: "Inter"
    weight: 500
    case: sentence
    cap_height: 0.023
    color: ink

cursor_block:
  width: 1ch
  height: 1.35em                   # 1.5 x cap height, from just above the caps to below the baseline
  color: ink
  blink_period_ms: [500, 950]      # half on, half off

label_box:
  border: line
  border_px: 2                     # at 1080p
  fill: black
  radius: small

pixel_field:
  glyphs: [square, circle, diamond, cross, plus, triangle, hash, percent, digit]
  size: [0.003, 0.008, 0.037]      # smallest, typical, largest; fraction of frame height
  coverage: [0.035, 0.06]          # share of the frame lit
  half_life_ms: 270                # half the glyphs are replaced in this time; they never drift
  color: ink

time:                              # milliseconds
  char: 33                         # launch videos: one character per frame at 30fps
  char_event: 75
  enter: 170                       # blur and fade in
  dim: 530
  label_swap: 530                  # one label replaces the next
  roll: 400
  punch_in: 900
  pull_out: 730
  black_before_logo: 600
  logo_hold: 3400
  black_after_logo: 1200
  event_end_hold: 1500             # each event end card
  wordmark_build: 800              # an event wordmark assembling itself

ease:
  out: "cubic-bezier(0.15, 1, 0.15, 1)"          # entrances and dimming
  punch: "cubic-bezier(0.22, 1, 0.36, 1)"        # camera pushing in on a screen
  pull: "cubic-bezier(0.33, 0.56, 0.32, 1)"      # camera pulling back out
  snap: "cubic-bezier(0, 0.9, 0, 1)"             # a list rolling to its next line
  fade: linear
  drift: linear

camera:
  punch:
    zoom: [1.5, 2.3]
    duration_ms: 900
    ease: punch
    pivot: fixed                   # the frame scales about one point; it doesn't pan
    motion_blur: heavy             # the screen smears while it moves, sharp again on landing
  pull:
    zoom: 0.5
    duration_ms: 730
    ease: pull
  between_moves: still
  event_drift:
    speed: 0.17                    # fraction of frame width per second, constant
    ease: drift

presenter:
  pip:
    size: 0.217                    # square, fraction of frame height
    inset: 0.027                   # from the top and right edges, fraction of frame height
    corner: top_right
  split:
    screen_width: 0.67             # screen on the left, presenter card on the right, fractions of frame width
  lower_third:
    corner: bottom_left
    box: dark, translucent, hairline border
    lines: [name, role]

footage:
  teaser: black_and_white          # high contrast
  people: natural                  # interviews, presenters and recaps: dark, low-key rooms in their own colour

legibility:
  min_text: 0.021                  # smallest text you're meant to read: the lower third

sound:
  launch:
    voiceover: presenter
    music: "quiet electronic bed under the voice"
  event:
    voiceover: none
    music: "driving electronic track that drops away under the end card"
    peak_at: 0.5
  sfx: none                        # typing is silent

layout:
  anchor: center
  logo_width: [0.08, 0.27]         # the mark alone, fraction of frame width

formats:
  launch:
    aspect: "16:9"
    size: [1920, 1080]
    fps: [24, 30]
    duration_s: [120, 200]
    palette: [black, ink, dim, dim-far, line]
    cuts: free
    tempo_bpm: 117
    loudness_lufs: [-20, -17]
  event:
    aspect: "16:9"
    size: [1920, 1080]
    fps: [25, 30]
    duration_s: [30, 60]
    palette: [black, ink, dim]
    shot_s: [1, 4]
    cuts: on_beat
    tempo_bpm: [96, 129]
    loudness_lufs: [-15, -13.5]
---

# Vercel: VIDEO.md

> Not affiliated with or endorsed by Vercel. Vercel's name, logo and fonts belong to Vercel.

Values in `code` refer to the tokens above.

## 1. Atmosphere

Black, white and very little else. A Vercel video looks like a terminal that learned to edit video. Short lines of lower-case mono type appear one character at a time behind a solid block cursor. Small labels sit in hairline boxes and stack up into diagrams. Old lines fade to grey as new ones arrive. Product videos are led by a person, a founder or product lead talking to camera, who stays in a small window while the screen does the explaining. Event videos swap the person for black-and-white footage, broken up by fields of tiny flickering glyphs. Nothing glows, nothing has a gradient, and every video ends on a mark on black.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.black` | #000000 | Every background, edge to edge |
| `color.ink` | #ffffff | Type, marks, glyphs, the cursor |
| `color.dim` | #565656 | Earlier lines, comments, secondary labels |
| `color.dim-far` | #3c3c3c | Lines pushed further back |
| `color.line` | #737373 | Borders on label boxes |

- Graphics are white on black and nothing else. Colour only enters through footage and screen recordings.
- Teaser footage is black and white with high contrast (`footage.teaser`). People on camera, in interviews, presenter shots and event recaps, are shot in dark, low-key rooms and keep their own colour (`footage.people`).
- Emphasis comes from brightness: the line that matters is white, everything before it steps down to `color.dim`, then `color.dim-far`.
- There's no lighting, glow, gradient or shadow.

## 3. Typography in Motion

- **Typed lines** use `type.line`: lower-case mono, centred, with `cursor_block` after the last character. Launch videos type at `time.char`, a character every frame; event videos type at `time.char_event`. A centred line stays centred as it grows. When the line is done the cursor keeps blinking (`cursor_block.blink_period_ms`).
- **Labels** use `type.label`: small mono words, often in a `label_box`. In a run of labels, each one replaces the last every `time.label_swap`, and a small counter underneath ticks up with them.
- **Statements** use `type.statement`: one short sans sentence that sums up what the labels just showed, usually with a number in it.
- **Lists** build line by line. Each line blurs and fades in over `time.enter`; the line before it dims to `color.dim` over `time.dim` on `ease.out`.
- **Rolling lists**: a fixed word stays put while the words beside it roll through, one line at a time on `ease.snap`, `time.roll` per line.
- **Captions** in event videos use `type.caption`: a short sans line, centred, over the pixel field.
- Nothing smaller than `legibility.min_text` is meant to be read.
- **Names** use `type.lower_third`: name and role in a small dark box, bottom left (`presenter.lower_third`).
- **Commands and URLs** on a launch end card use `type.command`, typed with the block cursor.

## 4. Motion & Easing

| Use | Curve | Duration |
|---|---|---|
| Lines and labels arriving, earlier lines dimming | `ease.out` | `time.enter`, `time.dim` |
| Camera pushing in on a screen | `ease.punch` | `time.punch_in` |
| Camera pulling back out | `ease.pull` | `time.pull_out` |
| A list rolling to its next line | `ease.snap` | `time.roll` |
| Fades, footage drift | linear | the whole shot |
| Typing | one step per character | `time.char`, `time.char_event` |

Motion is quick and stops dead. Things arrive in a few frames, then hold still. The only slow movement is the constant drift of footage in event videos.

## 5. Camera & Depth

- **Flat.** Graphics face the camera square on. There's no tilt, perspective or depth of field.
- **Punch in on screens.** On a screen recording, the camera pushes in by `camera.punch.zoom` onto the line or button being talked about, scaling about one fixed point (`camera.punch.pivot`) and smearing with motion blur until it lands (`camera.punch.motion_blur`). It holds still while it's explained, then pulls back out (`camera.pull`). Between moves it's locked off (`camera.between_moves`).
- **Event footage drifts** at a constant `camera.event_drift.speed` until the cut.

## 6. Scenes

**A. Cold open on the presenter**
The presenter talks to camera, full frame, in a dark room. Their name and role appear in a lower third (`presenter.lower_third`). Within seconds it cuts to black, with the presenter now in the corner window (`presenter.pip`).

**B. Label run**
One `type.label_large` in a `label_box` fills the middle of the frame. It's replaced by the next every `time.label_swap` while a counter underneath ticks up. Then every label appears at once, small, in a grid, and a `type.statement` with the final count lands under it.

**C. The brief**
A small mono heading in `type.label` and `color.dim`, then a title in `type.statement`, then short lines in `type.caption` that blur in one at a time (`time.enter`), each pushing the one before it to `color.dim`.

**D. File tree**
The product's structure as an indented mono tree in `type.command`, one line at a time, with a comment in `type.label` and `color.dim` beside each entry. As the presenter talks about each entry, that line goes white and the rest dim.

**E. Screen**
A real screen recording, dark UI, in the presenter's window layout or side by side (`presenter.split`). The camera punches in on what matters (`camera.punch`) and pulls back out.

**F. Pixel field**
Tiny white glyphs (`pixel_field.glyphs`, sized `pixel_field.size`) flicker in place across the frame, scattered loosely on a grid and covering `pixel_field.coverage` of it. Half of them are replaced every `pixel_field.half_life_ms`; none of them drift. Footage shows through the gaps, and a caption sits in a clear black patch in the middle. The same glyphs can assemble a shape, or eat away a photo cut-out of a person until it's gone.

**G. Typed line**
A single `type.line`, centred, typed behind the block cursor. Words can be replaced in place by retyping, or a list can roll beside a fixed word (`ease.snap`).

**H. Event recap**
Live footage from the event, cut on the beat (`formats.event.shot_s`), with occasional `type.line` words typed over it. The event's wordmark sits small in the top-left corner throughout.

**I. End card (launch)**
The install command or URL types on in `type.command` and the cursor blinks. Cut to black for `time.black_before_logo`. The product's mark cuts in, centred, at `layout.logo_width`, with no animation. The URL appears under it. Hold for `time.logo_hold`, then cut to black for `time.black_after_logo`.

**J. End cards (event)**
The URL types on in `type.line` and the cursor blinks. Hard cut to a short call to action, typed the same way. Hard cut to the event wordmark, small and centred: in a teaser it cuts in still, in a recap it assembles itself over `time.wordmark_build`. Each card holds for about `time.event_end_hold`.

## 7. Do's and Don'ts

**Do**
- Keep everything white on pure black.
- Type mono lines one character at a time, behind a solid block cursor that keeps blinking.
- Dim what came before instead of removing it.
- Keep motion fast, then completely still.
- Let a real person explain the product, and show the real product on screen.
- End on a mark on black.

**Don't**
- Use colour in graphics.
- Add glows, gradients, shadows or lighting.
- Use a thin line cursor, or ease the typing.
- Tilt the camera or add depth of field.
- Pan during a punch-in, or punch in without motion blur.
- Animate the product's mark on a launch end card.
- Add sounds to typing.
- Use Vercel's logo, wordmark, footage or product UI.

## 8. Formats & Aspect Ratios

**Launch video** (`formats.launch`): 16:9 at 24 to 30fps, two to three minutes, led by the presenter. A, then B, C and D in any order to explain the problem and the product, E to show it working, and I to close. F can bridge two sections.

**Event video** (`formats.event`): 16:9 at 25 or 30fps, 30 to 60 seconds, no presenter. A teaser runs F and G over black-and-white city footage, then J. A recap runs H, cutting on every second beat, then J.

**Sound** (`sound`)
- Launch: the presenter's voice leads, over a quiet electronic bed at about `formats.launch.tempo_bpm`, mixed at `formats.launch.loudness_lufs`.
- Event: no voice. A driving electronic track at `formats.event.tempo_bpm`, loud (`formats.event.loudness_lufs`), peaking around `sound.event.peak_at` and dropping away under the end card.
- Typing is silent (`sound.sfx`).

**Aspect ratios**
Both formats are 16:9.

## 9. Agent Prompt Guide

**Quick reference**
- Background `#000000`, everything else `#ffffff`, earlier lines `#565656`, box borders `#737373`
- Type: Geist Mono (or JetBrains Mono) lower case for typed lines and labels; Geist (or Inter) for statements
- Solid block cursor, 1ch wide, blinking; typing at one character per frame
- Entrances in about 170ms on `cubic-bezier(0.15, 1, 0.15, 1)`; old lines dim instead of leaving
- Camera only punches in on screens: about one fixed point, motion-blurred, `cubic-bezier(0.22, 1, 0.36, 1)` over 900ms, then back out
- Pixel-glyph fields over black-and-white footage in event videos
- Launch end: typed command, black, mark cut in, URL under it, hold, black. Event end: typed URL, typed call to action, wordmark

**Prompt**

> Read VIDEO.md and make a [launch | event] video for [product], following `formats.[launch | event]`. The problem it removes: [the pieces people build by hand today]. What it is: [one sentence]. Its structure or main screen: [files, steps or the UI to show]. Command or URL for the end card: [text].
