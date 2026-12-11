---
name: Figma
spec: video.md/0.2
summary: Short, punchy launch spots that move on twos. Two-line white titles on black arrive a line at a time, each line flashing yellow for a few frames. Between them, the product on a neutral canvas, busy with named multiplayer cursors, prompts being typed and a big black pointer clicking. Colour comes from the work on the canvas and the cursors, never the ground. Every spot ends on a tagline, a stepped collage of code tokens and coloured blocks, and the logo alone on black.

color:
  black: "#000000"                 # title cards, tagline, end card
  white: "#ffffff"                 # title type; white UI grounds
  canvas: "#dedede"                # the product canvas behind frames and windows
  canvas-dark: "#969696"           # a darker canvas, in one spot
  code-dim: "#161616"              # the code field behind titles, barely above black
  code-light: "#c4c4c4"            # the code field on the canvas grey
  accent-yellow: "#f9fc5d"         # a new title line on black, for a few frames
  accent-blue: "#0079ff"           # the same job on light grounds
  cursor-pink: "#ff22bc"           # multiplayer cursors and their name chips
  cursor-green: "#14ac5c"
  cursor-blue: "#0074ea"
  cursor-coral: "#f76854"
  cursor-yellow: "#fecb28"         # takes black text on its chip
  selection: "#2b96f2"             # outline on a frame or layer someone is working on
  glitch-paper: "#e6e5dd"          # the end collage's blocks...
  glitch-lavender: "#c2b9fb"
  glitch-red: "#fb4138"
  glitch-blue: "#03b0fc"
  glitch-green: "#66fc7e"
  glitch-purple: "#834df6"
  glitch-oxblood: "#711b1a"        # ...and the code text set on them

type:
  title:
    family: "Figma's sans"
    substitute: "Inter"
    weight: 400
    case: sentence
    x_height: 0.068                # fraction of frame height
    cap_height: 0.093
    line_pitch: 0.133              # baseline to baseline, fraction of frame height
    max_width: 0.71                # fraction of frame width
    lines: [1, 2]
    align: center
    color: white                   # black on light grounds
  token:                           # code in the end collage
    family: "a monospace"
    substitute: "JetBrains Mono"
    case: as-written               # "app.tsx", "var", "#00B6FF"
  code_field:                      # full-frame lines of CSS variables behind a title or between shots
    family: "a monospace"
    substitute: "JetBrains Mono"
    line_pitch: [0.085, 0.119]     # fraction of frame height: on black / on the canvas
    flicker: on twos               # characters blank out and return, a different scatter every step

motion:
  step_fps: 12                     # everything moves on twos at 24fps: 77-89% of changes hold for a frame
  line_stagger_ms: 167             # a title's second line arrives 4 frames after the first
  accent_flash_ms: 125             # a new line shows in the accent colour for 3 frames, then turns white
  exit_rise: [0.03, 0.04]          # a title can drift up this far (fraction of frame height) in its last ~170ms
  cursor_swoop: 0.065              # a cursor's fastest travel per step (1/12 s), fraction of frame height
  canvas_pullback: [0.30, 0.58]    # a working-canvas shot ends at this scale of where it began, over 4-12s (4 shots)

time:                              # milliseconds
  title_hold: [1300, 2200]
  tagline_hold: [1200, 1600]
  collage: [1200, 1300]            # the end collage, on twos
  logo_hold: [1400, 2600]          # median ~1500

layout:
  chip_height: [0.037, 0.063]      # cursor name chip, fraction of frame height, in wide canvas shots
  logo_height: [0.18, 0.23]        # the end logo, fraction of frame height, centred

sound:
  voiceover: none                  # 8 of 8
  tempo_bpm: 129                   # 5 of 6 launch spots
  loudness_lufs: [-14.0, -11.0]    # launch spots

formats:
  launch:
    aspect: "16:9"
    size: [1920, 1080]
    fps: 24                        # animated on twos
    duration_s: [24, 56]
    shot_s: [1.1, 2.2]             # median per spot
  showcase:
    aspect: "16:9"
    fps: 12
    duration_s: 35
    shot_s: 4.3
  brand:
    aspect: "16:9"
    fps: 24
    duration_s: 69
    shot_s: 1.0
---

# Figma: VIDEO.md

> Not affiliated with or endorsed by Figma. Figma's name, logo, product UI and fonts belong to Figma.

Values in `code` refer to the tokens above.

## 1. Atmosphere

Busy, collaborative and quick. A Figma launch spot feels like a full room working on one file: named cursors swooping to frames and changing them, prompts being typed, things snapping into place. It moves on twos, a hand-made stepped rhythm rather than smooth tweens. The grounds stay neutral (black, white, a pale grey canvas); the colour is in the work and the people. Short white titles on black punctuate it, and it always ends the same way: a tagline, a burst of code and colour, the logo.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.black` / `color.white` | #000000 / #ffffff | Title and end cards; white UI grounds |
| `color.canvas` / `color.canvas-dark` | #dedede / #969696 | The canvas the product sits on |
| `color.code-dim` / `color.code-light` | #161616 / #c4c4c4 | The code field, on black / on the canvas |
| `color.accent-yellow` | #f9fc5d | A new title line on black, for a few frames |
| `color.accent-blue` | #0079ff | The same on light grounds |
| `color.cursor-pink` / `-green` / `-blue` / `-coral` / `-yellow` | #ff22bc / #14ac5c / #0074ea / #f76854 / #fecb28 | Multiplayer cursors and name chips |
| `color.selection` | #2b96f2 | Selection outlines on what a cursor is working on |
| `color.glitch-*` | #e6e5dd, #c2b9fb, #fb4138, #03b0fc, #66fc7e, #834df6, #711b1a | The end collage |

- **Grounds are neutral.** Black for titles and the end, white or the pale canvas grey for the product. Across the six launch spots, a neutral grey or black is behind 97% of the measured shot time; the rest is pale cream or pale blue.
- **Colour comes from the work.** The designs on the canvas, the cursor chips and the end collage carry all the colour.
- **Accents are brief.** Yellow on black, blue on light, only while a title line arrives.
- No gradients, glows or lighting on the ground.

## 3. Typography in Motion

- **Titles** (`type.title`): one or two short lines in a regular-weight sans, centred, white on black (black on light grounds). Sentence case, often two clauses ("Structure your context. Ship your intent.").
- **A line at a time.** The first line arrives, the second follows `motion.line_stagger_ms` later, and the block re-centres as it grows. Each new line shows in the accent colour (`color.accent-yellow` on black, `color.accent-blue` on light) for `motion.accent_flash_ms`, then turns white.
- **Word swaps.** A title can hold its first line and swap the last words in turn ("Bring code to the canvas from / a frame / a web page / a GitHub repository"), each new phrase flashing the accent (1 spot).
- **Exit up.** In its last ~170ms a title can drift up by `motion.exit_rise` before the cut (2 of the 3 titles traced).
- **Typed UI text** is real: prompts and comments type in on screen.

## 4. Motion & Easing

| Use | Curve | Duration |
|---|---|---|
| Everything | stepped on twos (`motion.step_fps`) | — |
| Title line in | appears; accent flash, then white | `motion.accent_flash_ms` |
| Next title line | appears below; block re-centres | `motion.line_stagger_ms` |
| Title out | drift up, then hard cut | ~170ms |
| Shot to shot | hard cut | 1 frame |
| End collage | blocks pop and swap every step | `time.collage` |

- **On twos.** Every move, from cursors gliding to panels sliding to the end collage, updates 12 times a second at 24fps (77 to 89% of changes hold for a frame in all six launch spots). It reads as crafted rather than mechanical.
- **Cuts are fast**: median shots of 1.1 to 2.2 seconds in the launch spots.
- **The collage** builds on twos from a few blocks to a dense jumble of code tokens (`type.token`), solid blocks, circles and checker cells in `color.glitch-*`, then clears to the logo.

## 5. Camera & Depth

- **Flat and frontal.** The canvas is seen straight on; frames and windows never tilt (the 3D showcase is the exception).
- **Wide, then close.** Wide canvas shots show several frames and cursors at once (`layout.chip_height`); close-ups crop into one prompt box or button, where the black pointer is very large.
- **People are present as cursors, and the cursors do the work.** See 6.B.
- **The working canvas pulls back.** A long canvas shot slowly zooms out (`motion.canvas_pullback`) as more frames and more collaborators fill it.

## 6. Scenes

**A. Title on black**
One or two white lines arriving a line at a time with the accent flash, held `time.title_hold`, drifting up out. Behind them, a full-frame field of CSS-variable code (`type.code_field`) in `color.code-dim`, so faint it reads as texture, its characters flickering on twos.

**A2. Code to design**
The code field on the canvas (`color.code-light` on `color.canvas`, larger and closer) cuts to a frame that builds itself: pale placeholder blocks first, then the real pieces (heading, image, button) dropping in one at a time, a piece a step.

**B. Working canvas**
Several frames on `color.canvas`, full of real content (photos, prices, buttons), and named multiplayer cursors working on them. The view pulls back as the shot goes on (`motion.canvas_pullback`).
- **The cursor:** a solid arrowhead in the person's colour (`color.cursor-*`) with a white outline and a soft shadow, and its name chip (`layout.chip_height`, white text, black on yellow) fixed just under it. Arrow and chip move as one. Each person's arrowhead keeps its own angle. Cursors live on the canvas, so they shrink with it as the view pulls back.
- **How they move:** hand-animated on twos. A cursor makes a small curl over what it's working on, then swoops to the next target, fastest mid-flight (`motion.cursor_swoop`), and eases in to settle.
- **What they do:** every arrival changes the canvas. A frame gets a `color.selection` outline, a frame is duplicated into a variant beside it, an image or a layout swaps, a new frame appears. Cursors never just drift past.

**C. Close-up action**
A crop into one control: a prompt typed and sent, a button clicked by a large pointer, a toggle switched. A prompt box usually floats over the file it's about, not over an empty ground.

**D. Word swap**
A title on the canvas holding its first line while the last phrase swaps, each new phrase in the accent.

**E. Result**
The product's output appearing in place: a page built, a document written, a list filled.

**F. End**
A tagline on black (`time.tagline_hold`), the stepped collage (`time.collage`), then the logo alone, centred on black (`layout.logo_height`), held `time.logo_hold`. 5 of 6 launch spots; the sixth ends on a partner lockup on light grey.

## 7. Do's and Don'ts

**Do**
- Animate on twos.
- Keep grounds black, white or canvas grey, and let the work and the cursors bring the colour.
- Bring titles in a line at a time, each new line flashing the accent.
- Show people as named cursors, and make every cursor's arrival change something on the canvas.
- End on tagline, collage, logo.

**Don't**
- Use smooth 60fps tweens or long eases.
- Put colour or gradients on the ground.
- Hold any shot long; cut fast.
- Let cursors wander without doing anything.
- Use Figma's logo, product UI, typeface or cursor names.

## 8. Formats & Aspect Ratios

**Launch spot** (`formats.launch`): 16:9, 24 to 56 seconds, on twos, music only. Opens on a title (A) or straight on the product; alternates titles with canvas (B), close-ups (C) and results (E); ends on F. 6 of 8 videos.

**Showcase** (`formats.showcase`): a 35-second feature showcase at 12fps, with bold full-colour graphics made with the feature, ending on the collage and logo. 1 video.

**Brand** (`formats.brand`): a 69-second live-action video of people moving in a white studio, with selection boxes and pen paths drawn over them, ending on the logo on white. 1 video.

**Sound** (`sound`)
- No voiceover in any of the eight (`sound.voiceover`).
- The launch spots run on upbeat electronic music at `sound.tempo_bpm` (5 of 6), loud: `sound.loudness_lufs`.

**Aspect ratios**
These references are 16:9. Titles and the logo stay centred; title size is set against frame height.

## 9. Agent Prompt Guide

**Quick reference**
- Animate on twos (12 steps a second at 24fps); hard cuts every 1 to 2 seconds
- Titles: white, centred, one or two lines on black; each new line flashes `#f9fc5d` for 3 frames
- Behind titles, a faint flickering field of CSS code (`#161616` on black); frames build from placeholder blocks, a piece a step
- Product on a `#dedede` canvas or white; named cursors (solid arrowheads with the name chip fixed under them) swoop to frames and change them, while the view pulls back
- End: tagline on black, a stepped collage of code tokens and coloured blocks, the logo alone on black
- Music only, about 129 bpm, loud

**Prompt**

> Read VIDEO.md and make a launch spot for [product], following `formats.launch`. Titles, in order: [two-line titles]. Product moments, one per canvas or close-up shot: [list]. Collaborators' cursor names: [names]. Tagline: [line].

---

Source videos: [Find your flow state with the Figma agent](https://www.youtube.com/watch?v=xTkrKqbsDec) (Oct 2026) · [All our announcements from Config India](https://www.youtube.com/watch?v=Sdh_I7PSuew) (Oct 2026) · [Shared context with Figma Specs](https://www.youtube.com/watch?v=WEJ2cZBT3PA) (Oct 2026) · [More control over your design systems](https://www.youtube.com/watch?v=ThXrNXxpS-o) (Oct 2026) · [Code Layers: Collaborate with code on the canvas](https://www.youtube.com/watch?v=UMDUAHmhkT8) (Oct 2026) · [Ship data-backed websites with Payload](https://www.youtube.com/watch?v=PoTTuJ39gwA) (Oct 2026) · [3D Transforms are now in Figma](https://www.youtube.com/watch?v=IqrOeK4gyWg) (Nov 2026) · [The Figma canvas is now in ChatGPT](https://www.youtube.com/watch?v=nN06-Rq774Y) (Dec 2026)
