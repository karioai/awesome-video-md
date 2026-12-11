---
name: Notion
spec: video.md/0.2
summary: Warm off-white and black ink. Big semibold headlines are typed in behind a blinking bar cursor, lines stack and push each other up, and small things keep popping in beside the words. Product windows float over flat colour fields or full-bleed pictures, and hand-drawn faces give the work a cast. Every video ends on the mark, then the wordmark building out beside it.

color:
  ground: "#f5f5f2"                # warm off-white, the default ground
  white: "#ffffff"                 # one video uses pure white instead
  ink: "#000000"                   # headlines, illustrations, cursor
  field-blue: "#087de7"            # flat colour fields behind product windows
  field-peach: "#fdddc2"
  field-lavender: "#f0e9f6"
  field-mint: "#ddf0f5"
  field-navy: "#010738"            # one launch video moves to navy for its finale
  icon-purple: "#a86ceb"           # fills inside the black-outlined icon badges
  icon-orange: "#fa8833"
  icon-teal: "#2a9d97"
  chip-blue: "#2e7ecc"             # text of a blue inline chip
  chip-blue-fill: "#d1e4fa"        # its pill, shading down to chip-blue-fill-deep
  chip-blue-fill-deep: "#a9d4fd"
  chip-red: "#ac494b"              # text and border of a red inline chip
  chip-red-fill: "#fae7e5"

type:
  headline:
    family: "Notion's sans"
    substitute: "Inter"
    weight: 600                    # stem-to-cap ratio 0.179; Inter 600 is 0.175
    case: sentence
    cap_height: [0.078, 0.097]     # fraction of frame height (median ~0.09)
    color: ink
    lines: [1, 2]
  ui:
    family: "Notion's sans"
    substitute: "Inter"
    weight: 400                    # inside product windows

cursor_bar:
  color: ink
  blink_ms: [500, 330]             # on, off
  opening:                         # a video can open on the cursor alone
    height: 0.22                   # fraction of frame height
    width: 0.02

time:                              # milliseconds
  type_line: [300, 500]            # a whole headline line types in this long, whatever its length
  char: [10, 60]
  line_shift: 420                  # earlier lines move up as a new one arrives
  pop: 100                         # faces, chips and badges appearing beside a line
  lockup_build: 670                # mark alone to the full lockup (4 of 5 measured)
  lockup_hold: [1500, 5030]        # median ~2800; the video ends on it

ease:
  shift: "cubic-bezier(0.36, -0.15, 0.14, 0.97)"   # line shifting up: a slight wind-up, then a firm settle

layout:
  anchor: center
  headline_center_y: 0.5
  lockup_width: 0.25               # mark plus wordmark, fraction of frame width
  mark_height: [0.129, 0.14]       # fraction of frame height
  window:                          # product window over a colour field or picture
    width: 0.8                     # fraction of frame width
    height: 0.89
  pointer_close: 0.16              # pointer height in a zoomed-in UI shot, fraction of frame height

legibility:
  min_text: 0.025                  # height of the UI text a shot is about (0.025 to 0.043, median 0.035)

sound:
  launch:
    voiceover: none                # 3 of 3 launch videos
    music: "upbeat, light electronic or pop track"
    loudness_lufs: [-30.8, -13.6]  # very inconsistent across videos
  explainer:
    voiceover: narrator or on-camera host
    loudness_lufs: [-25.5, -14.3]

formats:
  launch:
    aspect: "16:9"
    size: [1920, 1080]
    fps: 24
    duration_s: [70, 90]
    shot_s: [1.0, 2.4]             # median per video
  explainer:
    aspect: "16:9"
    size: [1920, 1080]
    fps: 24
    duration_s: [40, 90]
    shot_s: [2.0, 5.3]
---

# Notion: VIDEO.md

> Not affiliated with or endorsed by Notion. Notion's name, logo, illustrations and fonts belong to Notion.

Values in `code` refer to the tokens above.

## 1. Atmosphere

Friendly, quick and plain-spoken. A Notion video feels like someone thinking out loud on a clean page: a line types in, another pushes it up, a chip or a little face pops in beside it, and the page fills with work. Product windows sit on bright colour fields or pictures, but everything returns to the warm off-white page and black ink. Hand-drawn faces make the people (and agents) in the story feel human. Nothing is glossy: no gradients on the ground, no 3D, no light effects.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.ground` | #f5f5f2 | The page: headlines, end card, most shots |
| `color.white` | #ffffff | Pure white page, in one video |
| `color.ink` | #000000 | Headlines, illustrations, cursor, mark |
| `color.field-blue` / `-peach` / `-lavender` / `-mint` | #087de7 / #fdddc2 / #f0e9f6 / #ddf0f5 | Flat fields behind product windows and cards |
| `color.field-navy` | #010738 | A dark finale, in one video |
| `color.icon-purple` / `-orange` / `-teal` | #a86ceb / #fa8833 / #2a9d97 | Fills inside black-outlined icon badges |
| `color.chip-blue` on `color.chip-blue-fill` | #2e7ecc on #d1e4fa → #a9d4fd | A rounded pill chip inside a headline |
| `color.chip-red` on `color.chip-red-fill` | #ac494b on #fae7e5 | A square-cornered, outlined chip inside a headline |

- The ground is the warm off-white page. Headlines are always black on it.
- Colour comes in as fields behind product windows, each shot on one flat colour, or as a full-bleed photo or painting behind the window (a sky, flowers, birds).
- Inside headlines, colour only appears in chips and in the fills of icon badges.
- There is no lighting: flat colour, soft drop shadows under windows and cards, nothing else.

## 3. Typography in Motion

- **Headlines** (`type.headline`) are big, semibold, sentence case, centred in the frame (`layout.anchor`, `layout.headline_center_y`), one or two lines, capitals at about 9% of frame height.
- **They're typed.** A thin black bar cursor (`cursor_bar`) leads the text; a whole line arrives in `time.type_line` regardless of length, so each character takes `time.char` and long lines type very fast. The cursor blinks on `cursor_bar.blink_ms` while the line holds.
- **A video can open on the cursor alone**, tall and blinking on an empty page (`cursor_bar.opening`), before the first word types in.
- **Lines stack.** When a new line arrives under the last, the earlier lines shift up over `time.line_shift` on `ease.shift`.
- **Sentences are built from parts**: a typed fragment, then a chip (a pill or an outlined box with an icon) snapping in to finish it, then a face popping in beside it (`time.pop`). Chips can change state in place: a tick unticks, a word is struck through.
- **Size changes can be cuts.** A headline that needs to get smaller can jump to its new size between frames rather than scale.
- **Shapes turn into the next thing.** A row of dots grows into a pill, and the pill becomes a chip.

## 4. Motion & Easing

| Use | Curve | Duration |
|---|---|---|
| Typing a line | linear, by character | `time.type_line` |
| Earlier lines shifting up | `ease.shift` | `time.line_shift` |
| Faces, chips, badges appearing | scale up from small | `time.pop` |
| Cursor blink | hard on and off | `cursor_bar.blink_ms` |
| Mark to lockup | the mark slides left as the wordmark fades or types in | `time.lockup_build` |
| Shot to shot | hard cut | 1 frame |

Movement is quick and small. Things land fast and hold still; the motion comes from the next thing arriving, not from drift.

## 5. Camera & Depth

- **Flat.** There is no 3D and no perspective; windows and cards face the camera.
- **Push-in by cut.** A product window shown wide (`layout.window`) is followed by a cut to a close-up of the part that matters, where UI text is large enough to read (`legibility.min_text`) and the pointer is big (`layout.pointer_close`).
- **Windows float or crop.** Product windows sit on a colour field or picture with a soft shadow, or run off the edge of the off-white ground in a close-up.
- **UI text** inside windows uses `type.ui`.
- **The pointer** is a plain black arrow that moves to a control and clicks it; the UI responds in the same shot.

## 6. Scenes

**A. Cursor open**
An empty page with the tall blinking cursor (`cursor_bar.opening`), then the first word typing in.

**B. Typed headline**
A centred headline typing in on the ground (`time.type_line`), holding with the cursor blinking. One or two lines.

**C. Building sentence**
A line types in and a chip snaps in to finish it, with a face popping in beside it. The next line arrives underneath and the first shifts up (`ease.shift`). Two or three lines build up this way.

**D. Window on a field**
A product window on a flat colour field or a picture, wide, with the pointer working in it. Cut to a close-up of the result.

**E. Cards on a field**
Single UI pieces (a message, a comment, a database row, an icon badge) on a flat colour field, appearing one after another.

**F. Morph**
A shape turns into the next element: dots into a pill, a pill into a chip.

**G. Presenter**
A host at a desk in a warm room, talking to camera, with full-screen cutaways to scenes D and E. Explainer format only.

**H. End**
Optionally a typed call to action ("Get started at …", 2 of 6). Then the mark alone, centred on the ground (`layout.mark_height`), and the wordmark appearing beside it as the mark slides left over `time.lockup_build`. The wordmark fades in, or types in letter by letter like a headline (1 of 6), or follows a brief sound waveform beside the mark (1 of 6). The lockup ends up `layout.lockup_width` wide. It holds for `time.lockup_hold` and the video ends on it.

## 7. Do's and Don'ts

**Do**
- Type headlines in, fast, behind the bar cursor.
- Keep headlines black, semibold, centred and in sentence case.
- Stack lines and let new ones push old ones up.
- Finish sentences with chips and faces.
- Put product windows on flat colour fields or pictures, then cut in close so the UI text reads (`legibility.min_text`).
- End on the mark building into the lockup.

**Don't**
- Fade or slide headlines in; type them.
- Add gradients, glows or 3D to the ground or the type.
- Hold a still shot for long: outside the end card, shots last `formats.launch.shot_s` and a holding headline keeps its cursor blinking.
- Use Notion's logo, characters, illustrations or product UI.

## 8. Formats & Aspect Ratios

**Launch video** (`formats.launch`): 16:9 at 24fps, 70 to 90s, music only. Cuts every `formats.launch.shot_s`, with long stretches of continuous type and morphs between them. Opens on the cursor or a typed "Meet …" (scenes A, B), works through the product in building sentences and windows on fields (C to F), ends on scene H.

**Explainer** (`formats.explainer`): 16:9 at 24fps, 40 to 90s, spoken by a narrator or a host on camera (scene G), with the same building sentences and windows as cutaways.

**Sound** (`sound`)
- Launch videos have no voiceover (`sound.launch.voiceover`), just a light, upbeat music track (`sound.launch.music`).
- Explainers are carried by a narrator or host (`sound.explainer.voiceover`), with music low underneath.
- Loudness is inconsistent across the references (`sound.launch.loudness_lufs`, `sound.explainer.loudness_lufs`).

**Aspect ratios**
These references are 16:9. Headlines and the lockup stay centred; headline size is set by `type.headline.cap_height` against frame height.

## 9. Agent Prompt Guide

**Quick reference**
- Ground `#f5f5f2`, ink `#000000`; colour fields `#087de7`, `#fdddc2`, `#f0e9f6`, `#ddf0f5`
- Headlines: semibold Inter, sentence case, centred, capitals about 9% of frame height, typed in 0.3–0.5s per line behind a blinking bar cursor
- New lines push old ones up over 420ms on `cubic-bezier(0.36, -0.15, 0.14, 0.97)`
- Chips and hand-drawn faces pop in beside the words
- Product windows on flat colour fields, then cut in close with a big black pointer
- End: the mark alone, then the wordmark building out beside it, held to the end

**Prompt**

> Read VIDEO.md and make a [launch | explainer] video for [product], following `formats.[launch | explainer]`. Opening line: [typed headline]. Building sentences: [2–3 lines, each finished by a chip]. Product moments, one per window: [what the product does]. Call to action: [URL].

---

Source videos: [Introducing Notion 3.0: Agents](https://www.youtube.com/watch?v=R1cF4T4lgI4) (Sep 2025) · [Introducing Custom Agents](https://www.youtube.com/watch?v=--GOwV4Z3UQ) (Feb 2026) · [Meet Custom Agents: Your 24/7 AI Team](https://www.youtube.com/watch?v=yrEic418kjg) (Feb 2026) · [What is Notion?](https://www.youtube.com/watch?v=3HLMH9t1Q-g) (Mar 2026) · [Build a Q&A agent that finds answers in Notion](https://www.youtube.com/watch?v=dLz0wCyxN9E) (Aug 2026) · [Introducing Notion Notetaker](https://www.youtube.com/watch?v=cpGUz4a8W1A) (Dec 2026)
