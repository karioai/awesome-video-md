---
name: Vercel
spec: video.md/0.2
summary: Black on white and very plain. One continuous take on an empty white canvas: a black prompt bar, a product that builds itself, and a camera that pushes in, holds still, and pulls back out. Event teasers flip to black, with huge type at a tilt.
references:
  - "Introducing v0: Generative UI: https://www.youtube.com/watch?v=By9wCB9IZp0"
  - "Vercel Ship 2024: https://www.youtube.com/watch?v=PHvw0IP7dEU"
  - "Vercel Ship 2025: https://www.youtube.com/watch?v=vbhNyRNNYjc"

color:
  canvas: "#ffffff"
  ink: "#000000"
  bar: "#191919"                   # the prompt bar
  bar-text: "#ffffff"
  ghost: "#cfcfcf"                 # lines waiting above and below the bar
  title-grey: "#8f8f8f"            # opening line before it turns into the bar
  shadow: "#c8c8c8"                # soft drop shadow under the bar and windows
  select: "#0062d1"                # selection outline and tag inside the UI
  select-fill: "#b8dcf8"
  night: "#000000"                 # event videos
  night-surface: "#090a0d"
  paper: "#c8c5c9"                 # big type in event videos, slightly off white

type:
  title:
    family: "Geist"
    substitute: "Inter"
    weight: 600
    case: sentence
    cap_height: 0.033              # fraction of frame height, inside the bar
    tracking: -0.01em
    color: bar-text
  opener:
    inherits: title
    cap_height: 0.042              # the opening line, before it becomes the bar
    color: title-grey
  ui:
    family: "Geist"
    substitute: "Inter"
    weight: 400
  url:
    family: "Geist"
    substitute: "Inter"
    weight: 500
    case: lower
    cap_height: 0.03
    color: ink
  event:
    family: "Geist Mono"
    substitute: "JetBrains Mono"
    weight: 400
    case: upper
    cap_height: 0.037
    tracking: 0.04em
    color: ink                     # on night, flip to white
  event_display:
    family: "Geist"
    substitute: "Inter"
    weight: 600
    cap_height: 0.6                # cropped: one or two letters fill the frame

cursor_text:                       # in the prompt bar
  shape: bar
  width: 0.06em
  height: 1.1em
  color: bar-text
  blink: false

cursor_pointer:                    # in UI walkthroughs
  shape: system_arrow              # the normal arrow; a hand over things you can click
  height: 0.03                     # fraction of frame height
  color: ink

bar:
  height: 0.13                     # fraction of frame height
  width: 0.73                      # fraction of frame width
  radius: full
  shadow: soft                     # color.shadow, blurred, slightly below

time:                              # milliseconds
  char: 100                        # average; the rhythm varies by ±40, like a person typing
  word_stagger: 100
  opener_in: 700
  sweep: 250                       # a thin line crosses the opening line
  bar_open: 980
  roll: 700
  roll_hold: 750
  camera_move: 1100
  hold: 1500
  cursor_move: 400
  popover_in: 550
  flip: 700
  mark_draw: 1400
  wordmark_out: 600
  end_hold: 1500
  end_fade: 1200
  event_text_fade: 1100
  event_line_stagger: 700
  event_text_hold: 2000

ease:
  move: "cubic-bezier(0.58, 0.15, 0.28, 1)"      # camera, rolls, the bar moving
  open: "cubic-bezier(0.07, 0.13, 0.14, 1)"      # the bar opening; things arriving
  reveal: "cubic-bezier(0.6, -0.1, 0, 1)"        # the wordmark sliding out
  fade: linear
  drift: linear

camera:
  take: continuous                 # launch videos are one shot with no cuts
  push:
    zoom: 2.0                      # push in to 2x, pull back to 1x
    duration_ms: 1100
    ease: move
  pull_wide:
    zoom: 0.3                      # far back, to show many results at once
    duration_ms: 1400
    ease: move
  between_moves: still             # locked off; nothing drifts while you read
  flip:
    axis: vertical
    angle_deg: 180                 # the window turns over to show its code, then back
    duration_ms: 700
    ease: move
  event_drift:
    speed: 0.17                    # fraction of frame width per second, constant
    zoom_per_s: 0.1
    dutch_deg: 25                  # the type sits at a steep tilt
    ease: drift
  depth_of_field:
    launch: none                   # everything sharp
    event: shallow                 # frame edges fall soft
  roll_at_rest_deg: 0

panels:
  depth: flat                      # front-on, no perspective except during a flip
  window: canvas                   # white window, hairline border, soft shadow, on the white canvas
  bleed: on_push                   # wide shots leave white space all round; pushed-in shots crop the window

legibility:
  min_text: 0.022                  # smallest text you're meant to read, after a push-in

sound:
  music: "clean, mid-tempo electronic groove that builds steadily and stops with the logo"
  peak_at: 0.7
  voiceover: none
  sfx:
    bar_opens: soft, low hit
    window_flips: light swish
    result_appears: soft tick
  sfx_level: under_music
  typing: silent                   # no key clicks
  whoosh: none

layout:
  anchor: center
  logo_width: 0.41                 # mark plus wordmark, fraction of frame width
  mark_width: 0.1
  title_safe: 0.9

formats:
  launch:
    aspect: "16:9"
    size: [1920, 1080]
    fps: 60
    duration_s: [30, 50]
    palette: [canvas, ink, bar, bar-text, ghost, shadow]
    cuts: none
    tempo_bpm: 100
    loudness_lufs: -17
  event:
    aspect: "16:9"
    size: [1920, 1080]
    fps: 60
    duration_s: 30
    palette: [night, night-surface, paper]
    shot_s: [2, 3]
    cuts: hard
    tempo_bpm: [90, 150]
    loudness_lufs: [-15, -11]
---

# Vercel: VIDEO.md

> Not affiliated with or endorsed by Vercel. Vercel's name, logo and fonts belong to Vercel.

Values in `code` refer to the tokens above.

## 1. Atmosphere

Plain and confident. Launch videos are black on pure white, with nothing in the frame but the product. The whole video is one continuous take: a question becomes a prompt bar, the prompt is typed, and the product builds itself in front of you. The camera pushes in to show a detail, holds perfectly still while it changes, and pulls back out. There are no captions and no voice. The product answers the prompt and that's the story. Event teasers flip it all to black: huge cropped type at a steep tilt, drifting past a shallow-focus camera, then small quiet text cards.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.canvas` | #ffffff | Everything behind the product, edge to edge |
| `color.ink` | #000000 | Marks, URL and end card |
| `color.bar` | #191919 | The prompt bar |
| `color.bar-text` | #ffffff | Text in the bar |
| `color.ghost` | #cfcfcf | Waiting prompts above and below the bar |
| `color.title-grey` | #8f8f8f | The opening line before it becomes the bar |
| `color.shadow` | #c8c8c8 | Soft shadow under the bar and windows |
| `color.select` / `color.select-fill` | #0062d1 / #b8dcf8 | Selected element inside the UI only |
| `color.night` / `color.night-surface` | #000000 / #090a0d | Event videos |
| `color.paper` | #c8c5c9 | Large type in event videos |

- Launch videos are black and white. Colour only appears inside the product UI, and only where it means something: a selection, a status tag, a chart.
- There's no lighting and no gradient. The only depth is a soft shadow under the bar and windows.
- Event videos are black, with off-white type in `color.paper`. Grain and particle dissolves add the texture.

## 3. Typography in Motion

- **The opening line** uses `type.opener`: a short question in `color.title-grey`, centred. Its words fade in one after another, `time.word_stagger` apart, over `time.opener_in`.
- **The line becomes the bar.** A thin black line sweeps across it over `time.sweep`, then opens top and bottom into the prompt bar over `time.bar_open` on `ease.open`. The question is now the placeholder inside, in `type.title`.
- **Prompts are typed.** The placeholder clears in a single frame and the prompt types on at `time.char`, with an uneven, human rhythm. The cursor is a thin bar and never blinks.
- **Alternatives roll.** Other prompts wait above and below the bar in `color.ghost` and roll through it one line at a time on `ease.move`, `time.roll` per line with `time.roll_hold` between.
- **UI text** uses `type.ui`. It's too small to read in wide shots; the camera pushes in when it matters, so readable text is at least `legibility.min_text` of frame height.
- **The URL** on the end card uses `type.url`: small, lower case, black, centred.
- **Event text** uses `type.event`: upper-case mono, centred, one or two lines. Each line fades in over `time.event_text_fade`, the second `time.event_line_stagger` after the first. Display type in event shots (`type.event_display`) is cropped so a letter or two fills the frame.

## 4. Motion & Easing

| Use | Curve | Duration |
|---|---|---|
| Camera push and pull, rolls, the bar moving | `ease.move` | `time.camera_move`, `time.roll` |
| The bar opening, popovers, things arriving | `ease.open` | `time.bar_open`, `time.popover_in` |
| Wordmark sliding out from behind the mark | `ease.reveal` | `time.wordmark_out` |
| Window flipping to show its code | `ease.move` | `time.flip` |
| Fades and event drifts | linear | `time.end_fade`, `time.event_text_fade`, the whole shot |
| Pointer | short, direct moves | `time.cursor_move` |

One curve does almost everything: `ease.move`, a smooth ease-in-out that lands softly. Arrivals use the sharper `ease.open`. Every move finishes and comes to rest before the next begins.

## 5. Camera & Depth

- **One take.** Launch videos never cut (`camera.take`). Everything is joined by camera moves.
- **Push, hold, pull.** The camera pushes in to `camera.push.zoom` onto the part that's about to change, holds perfectly still while it changes, then pulls back to the full window. Between moves it's locked off (`camera.between_moves`).
- **Flat.** The UI faces the camera square on, with no perspective (`panels.depth`). The only 3D move is the flip: the window turns over around its vertical axis to show its code, holds, and turns back (`camera.flip`).
- **White space.** In wide shots the window sits on the white canvas with room all round. Push-ins crop it (`panels.bleed`).
- **The wide pull.** To show range, the camera pulls far back (`camera.pull_wide`) to a grid of many results on white.
- **Event videos** drift instead: a constant-speed move with slow zoom (`camera.event_drift`) over type set at a steep tilt, with a shallow focus that leaves the frame edges soft.

## 6. Scenes

**A. Mark draws on**
The product's mark draws itself as an outline over `time.mark_draw`, fills solid, holds briefly and fades out. White canvas.

**B. Question becomes the bar**
The opening line fades in word by word (`type.opener`). A line sweeps across it and opens into the black prompt bar on `ease.open`. An avatar and the bar's buttons appear as it settles.

**C. Typed prompt**
The placeholder clears in one frame. The prompt types on at `time.char`. No key clicks.

**D. Prompt roll**
Other prompts roll through the bar on `ease.move`, holding for `time.roll_hold` on each, and stop on the one that gets built. The lines above and below sit in `color.ghost`.

**E. It builds**
The bar slides down to the bottom of the frame on `ease.move` and the product's answer builds in a white window in the centre. The camera holds.

**F. Push and change**
The camera pushes in (`camera.push`) onto one part of the result. The pointer moves to it, clicks, and a small popover with its own prompt opens on `ease.open`. The instruction types on, and the UI changes in place. The camera pulls back out.

**G. Code flip**
The window flips over (`camera.flip`) to show the code behind it, holds about a second, and flips back.

**H. Wall of results**
The camera pulls far back (`camera.pull_wide`) to a grid of many different results, each with its prompt underneath. Hold.

**I. End card (launch)**
Cut to the product's URL in `type.url`, centred. Hold. Cut to the company mark alone at `layout.mark_width`. The mark moves aside as the wordmark slides out from behind it on `ease.reveal`, over `time.wordmark_out`. Hold for `time.end_hold`, then fade to white over `time.end_fade`.

**J. Tilted type (event)**
Huge cropped letters or a single UI element in `color.paper` on `color.night`, set at `camera.event_drift.dutch_deg`, drifting at constant speed. Parts of the letters break apart into particles. Hard cut every `formats.event.shot_s`.

**K. Event card**
Hard cut to black. The date, then the place, fade in line by line in `type.event`, hold for `time.event_text_hold`, and fade out. The same again for the URL. The music drops away underneath.

## 7. Do's and Don'ts

**Do**
- Keep launch videos to one continuous take on white.
- Let the prompt drive the story: something is asked, then it gets built.
- Push in before a detail changes, hold still while it changes, then pull out.
- Use `ease.move` for nearly every move and let each move finish.
- Keep the UI flat and front-on.
- Keep colour inside the product.

**Don't**
- Cut between shots in a launch video.
- Drift, wobble or tilt the camera in a launch video, or move while something is changing.
- Add captions, labels or voiceover to explain what's happening.
- Add gradients, glows, lighting or a dark background to a launch video.
- Blink the cursor or add key-click sounds.
- Fill wide shots edge to edge; the white space around the window is part of the look.
- Animate the logo with anything but the wordmark sliding out from behind the mark.
- Use Vercel's logo, wordmark or product UI.

## 8. Formats & Aspect Ratios

**Launch video** (`formats.launch`): 16:9 at 60fps, 30–50s, one take. Scenes A → B → C → D → E, then one or two rounds of F, optionally G and H, ending on I.

**Event video** (`formats.event`): 16:9 at 60fps, about 30s. Opens on black, runs tilted type and product details in short drifting shots (scene J), hard cut on the beat, and ends on text cards (scene K) with the event mark last.

**Sound** (`sound`)
- Launch: a clean electronic groove at about `formats.launch.tempo_bpm`, building steadily to `sound.peak_at` and stopping with the logo. Mixed at `formats.launch.loudness_lufs`. No voiceover.
- Event: louder and harder (`formats.event.loudness_lufs`), cutting to near silence for the text cards.
- Sound effects are rare and quiet: a soft low hit as the bar opens, a light swish on the flip, a tick when a result appears (`sound.sfx`). Typing is silent.

**Aspect ratios**
Both formats are 16:9. For square or vertical, keep the bar at `bar.width` of frame width and centre everything; the camera moves the same way.

## 9. Agent Prompt Guide

**Quick reference**
- White canvas `#ffffff`, black ink `#000000`, prompt bar `#191919` with white text, waiting prompts `#cfcfcf`
- Type: Geist (or Inter) semibold, sentence case; mono upper case for event text
- One continuous take, no cuts; camera pushes in 2×, holds still, pulls back, all on `cubic-bezier(0.58, 0.15, 0.28, 1)`
- Arrivals on `cubic-bezier(0.07, 0.13, 0.14, 1)`; prompts typed at about 100ms per character, no key clicks
- Flat, front-on UI in a white window with a soft shadow; white space around it in wide shots
- End: URL card, then the mark, with the wordmark sliding out from behind it, then fade to white
- Sound: steady electronic groove around 100 bpm, few effects

**Prompt**

> Read VIDEO.md and make a [launch | event] video for [product], following `formats.[launch | event]`. Opening question: [a short question the product answers]. Prompt to type: [what the user asks for]. The result: [the product's main screen, with realistic content]. Change to make on a push-in: [one edit].
