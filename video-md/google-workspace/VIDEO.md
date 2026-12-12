---
name: Google Workspace
spec: video.md/0.2
summary: Short feature videos told through the product's own interface. A centred icon and two-line title rise in on white, then a hard cut lands on the app, and the camera zooms hard into each control as a pointer clicks and a prompt types itself. Between demos, kinetic type plays on deep navy or blue gradients. Every video ends on a white lockup with a one-line call to action that builds word by word. Music only, no narrator.

color:
  white: "#ffffff"                 # main ground: title cards, the app, end card
  ink: "#1f1f1f"                   # titles and lockups on white (measured #1e1e1e to #212121)
  ink-on-dark: "#ffffff"
  accent: "#3084ff"                # one highlighted word on dark ("collaborate")
  navy: "#0f1019"                  # dark ground for kinetic type (measured #0f0e17 to #14182f)
  blue: "#3084fc"                  # saturated blue ground: deep end
  periwinkle: "#849cfe"            # same ground: light end, bottom right
  mist: "#ccdfff"                  # soft blue ground: light end (measured #b5d1fd to #e8f1ff)
  mist-deep: "#92b8fb"             # soft blue ground: lower corners
  legal: "#a6a5aa"                 # fine print

gradient:
  blue: [blue, periwinkle]         # diagonal, top left to bottom right
  mist: [mist, mist-deep]          # pale centre, deeper at the bottom corners

type:
  title:
    family: "Google Sans"
    substitute: "Figtree"
    weight: 400
    case: sentence
    cap_height: [0.077, 0.085]     # fraction of frame height
    line_pitch: 0.107              # baseline to baseline
    tracking: tight                # letters set close
    color: ink
    lines: [1, 3]
    width: [0.50, 0.90]            # longest line, fraction of frame width
  statement:                       # kinetic type between demos
    inherits: title
    cap_height: [0.075, 0.19]      # large on the soft blue ground
  lockup:
    inherits: title
    cap_height: [0.085, 0.089]     # the suite name on the end card
  legal:
    weight: 400
    line_height: 0.012
    color: legal
    position: [0.5, 0.97]          # centred, bottom of frame, during product footage

layout:
  icon_height: 0.104               # product icon on the title card, fraction of frame height
  icon_center_y: 0.31
  title_center_y: 0.56             # centre of the title block under the icon

title:                             # how a title card enters
  rise: [0.08, 0.14]               # fraction of frame height, travelled upward
  rise_ms: 800
  fade_ms: [400, 700]              # to full opacity; ink deepens from light grey as it fades in
  line_stagger_ms: 100             # the second line follows the first
  hold_s: [2.9, 3.0]               # then a hard cut to the app (two cards in a row: 6.0s)

camera:                            # moves over the app
  zoom_in: [1.4, 2.9]              # scale reached by one push
  zoom_out: [0.34, 0.71]           # scale reached by one pull-back
  move_ms: [650, 750]
  moves: [6, 9]                    # per video
  hold_s: [1.5, 10]                # still between moves while the app works

pointer:
  arrow: system                    # plain arrow while navigating
  hand_height: 0.26                # a large outlined hand for the click that matters, fraction of frame height

kinetic:
  carousel_step_ms: 800            # stacked phrases: one sharp, its neighbours blurred and faded
  word_stagger_ms: 170             # words of a line arriving one at a time

endcard:
  duration_s: [1.7, 3.3]
  lockup_in_ms: 650                # lockup rises and sharpens from blur
  tagline_word_ms: 170             # call to action builds one word at a time

ease:
  rise: "cubic-bezier(0, 0, 0.25, 1)"            # title card entrance
  camera: "cubic-bezier(0.24, 0.15, 0.2, 1)"     # zooms over the app: a short start, a long settle

sound:
  voiceover: none                  # the only speech heard is inside one product demo
  music: "one produced track"
  loudness_lufs: [-19.1, -9.9]

formats:
  feature:
    aspect: "16:9"
    size: [1920, 1080]
    fps: 30                        # one at 60
    duration_s: [23, 68]
---

# Google Workspace: VIDEO.md

> Not affiliated with or endorsed by Google. Google, Workspace, Gemini, their names, icons and fonts belong to Google.

Values in `code` refer to the tokens above.

## 1. Atmosphere

Clean, bright and practical. Each video shows one thing the product does, from asking to finished result, inside the real interface. The design stays out of the way: white everywhere, near-black type, one blue. Energy comes from the camera, which pushes hard into each control and settles fast, and from short kinetic-type moments that break up the demo. Nothing is decorative; every frame is either a title or the product working.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.white` | #ffffff | Main ground: title cards, the app, end card |
| `color.ink` | #1f1f1f | Titles and lockups |
| `color.ink-on-dark` | #ffffff | Type on navy and blue |
| `color.accent` | #3084ff | One highlighted word on dark |
| `color.navy` | #0f1019 | Dark ground for kinetic type |
| `gradient.blue` | `color.blue` #3084fc → `color.periwinkle` #849cfe | Saturated ground for a phrase carousel |
| `gradient.mist` | `color.mist` #ccdfff → `color.mist-deep` #92b8fb | Soft ground for a large statement |
| `color.legal` | #a6a5aa | Fine print |

- **White is the default.** Title cards, the app and the end card all sit on white. Colour comes from product icons and the interface itself.
- **Kinetic-type beats change the ground.** Deep navy with a soft blue light glowing from one corner, a saturated blue gradient, or a pale mist that deepens toward the bottom corners. One video can use all three.
- **Blue is the only accent.** It marks one word on dark ("designed to `collaborate`"), the text caret, selected controls and focus rings.
- The assistant's spark keeps its own multicolour gradient. That's the only multicolour element.

## 3. Typography in Motion

- **One family, one regular weight** (`type.title`): sentence case, set tight, near-black on white.
- **Title card:** the product icon (`layout.icon_height`) above a one- to three-line title naming the feature ("Create a prioritization matrix / with Sheets canvas"). Both are centred: the icon at `layout.icon_center_y`, the title block around `layout.title_center_y`.
- **Titles rise into place.** The block travels up `title.rise` over `title.rise_ms` on `ease.rise` while fading in over `title.fade_ms`. The ink deepens from light grey to `color.ink`. The second line follows `title.line_stagger_ms` behind and rises from under a hidden edge.
- **Other entrances, used one per video:**
  - typed with a blue caret, with product icons set inline in the sentence
  - a large statement placed word by word, re-centring as each word lands (`kinetic.word_stagger_ms`)
  - a vertical carousel of phrases, where the current one is sharp and its neighbours are blurred and faded (`kinetic.carousel_step_ms`)
- **Statements are big.** They share the title face (`type.statement.inherits`) and on the mist ground reach `type.statement.cap_height` of up to 19% of frame height. The lockup uses the same face too (`type.lockup.inherits`).
- **Fine print** (`type.legal`) sits centred at the foot of the frame whenever product footage is on screen ("Sequences shortened. Results may vary.").

## 4. Motion & Easing

| Use | Curve | Duration |
|---|---|---|
| Title card rising in | `ease.rise` | `title.rise_ms` |
| Camera push or pull over the app | `ease.camera` | `camera.move_ms` |
| Title card to app | hard cut | 1 frame |
| App to end card | pull back and fade to white | under 1s |
| Lockup arriving | rise and unblur | `endcard.lockup_in_ms` |
| Call-to-action words | one at a time | `endcard.tagline_word_ms` apart |

Camera moves start fast and take a long time to settle: half the distance is covered in the first 0.13s, and the rest eases out. Between moves the frame is still and the app does the work: typing, menus opening, charts building.

## 5. Camera & Depth

- **The app fills the frame.** The camera pushes in `camera.zoom_in` (up to 2.9 times) to the control in use, so a menu or prompt box fills the screen, then pulls back (`camera.zoom_out`) to show the result.
- **`camera.moves` moves per video**, separated by holds of `camera.hold_s` while something happens on screen.
- **Two pointers.** A plain arrow for navigation (`pointer.arrow`). For the one click that matters, such as choosing the assistant or sending a prompt, a large outlined hand presses the control at `pointer.hand_height`.
- **Flat.** No tilt, perspective or device frames. The interface is shown straight on, edge to edge.

## 6. Scenes

**A. Title card**
The product icon and the feature title rising in on white (`title`). Hold `title.hold_s`, then a hard cut. Sometimes two cards in a row: a question ("Missed a meeting?"), then the answer.

**B. Kinetic open** (instead of A)
The ground is navy. A glowing pointer flies in and the line forms behind it: "One agent / designed to `collaborate`". Then a phrase carousel on `gradient.blue`.

**C. Ask**
The app at full frame, then a push into the assistant panel. The arrow opens a menu and picks a tool, and the prompt types itself out. The hand presses send.

**D. Result**
Pull back as the result builds in the app: a dashboard, a matrix, a document, a recap. Then push in on one detail the pointer adjusts, such as dragging a slider, opening a point or editing a chip.

**E. Statement**
A large phrase on the mist ground or on navy ("Peel back every layer", "Fresh inspiration") to start the next section.

**F. End card**
The app pulls back and fades to white. The suite name lockup (`type.lockup.cap_height`) rises in with the assistant's name under it, then the call to action builds word by word ("Try it today in Google Sheets"). Hold to the end (`endcard.duration_s`).

## 7. Do's and Don'ts

**Do**
- Show one feature per video, from the ask to the result, in the real interface.
- Open on the icon and title rising in on white, then cut straight into the app.
- Push the camera hard into each control and let it settle; hold still while the app works.
- Use a plain arrow to navigate and the large hand for the key click.
- Keep to white, near-black and one blue, with colour from icons and the product.
- End on the lockup and a call to action that builds word by word.

**Don't**
- Use a narrator, people on camera or device frames.
- Tilt the interface or put it in perspective.
- Ease the camera in slowly. It starts fast.
- Add decorative shapes, patterns or extra accent colours.
- Animate the title in letter by letter or from the side; it rises as a block.
- Use Google's names, icons, spark or fonts.

## 8. Formats & Aspect Ratios

**Feature video** (`formats.feature`): 16:9 at 30fps, 23 to 68s. A title card or kinetic open (scene A or B), the ask (C), the result (D), an optional statement and second demo (E, then C and D again), and the end card (F).

**Sound** (`sound`)
- One produced music track (`sound.music`), no voiceover (`sound.voiceover`).
- Integrated loudness varies widely across the set (`sound.loudness_lufs`).

**Aspect ratios**
These references are 16:9. Title cards stay centred, and type is sized by `type.title.cap_height` against frame height.

## 9. Agent Prompt Guide

**Quick reference**
- White ground, near-black `#1f1f1f` type, one blue `#3084ff`; navy `#0f1019` and blue gradients only for kinetic-type beats
- Title card: icon at 31% of frame height, two-line title below, capitals about 8% of frame height, rising 8 to 14% over 0.8s, then a hard cut after 3s
- The app edge to edge; the camera pushes 1.4 to 2.9 times into each control over about 0.7s (fast start, long settle), then holds
- Plain arrow for navigation, a large outlined hand for the key click
- Fine print centred at the bottom during product footage
- End card: suite lockup rises in, call to action builds word by word
- Music only, no voiceover

**Prompt**

> Read VIDEO.md and make a feature video for [product], following `formats.feature`. Feature title: [two short lines]. The ask: [the prompt or action, step by step]. The result: [what the app builds]. Optional statement: [three or four words]. End card: [suite name] with [assistant name]; call to action: [Try it today in …].

---

Source videos: [Catch up on missed meetings with video recaps in Google Meet](https://www.youtube.com/watch?v=JQ-j9-8UrUg) (Dec 2026) · [Meet the Gemini agent in Google Workspace](https://www.youtube.com/watch?v=PuNNzJUFQGs) (Dec 2026) · [Nano Banana 3 has arrived in Google Pics](https://www.youtube.com/watch?v=P8LZhFWtxlw) (Dec 2026) · [Analyzing product feedback or campaign performance is made easy with Sheets canvas](https://www.youtube.com/watch?v=Qpx2__eRtHU) (Nov 2026) · [Now, you can turn complex financial forecasts into interactive visual models in moments](https://www.youtube.com/watch?v=65swDPcYNvQ) (Oct 2026) · [Bridge code and agentic collaboration with Markdown support in Docs and Drive](https://www.youtube.com/watch?v=mVGozyWtgjY) (Oct 2026) · [Use Sheets canvas to plot raw feature requests onto an interactive 2x2 effort vs. impact matrix](https://www.youtube.com/watch?v=o0gMKOIGdQo) (Oct 2026)
