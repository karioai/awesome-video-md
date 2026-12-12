---
name: Apple Liquid Glass
spec: video.md/0.2
summary: How Apple shows its Liquid Glass material on video. Clear glass bars, buttons and sheets float over the app content as it scrolls, bending it at their edges and taking their light or dark tint from whatever passes beneath. The glass behaves like a liquid. A button opens into a menu and flows back into itself, a tab bar shrinks out of the way on scroll, and a small control grows into a full sheet. Close-ups of these moments alternate with macro shots of real water and glass and with a designer speaking to camera. The videos end on a pale lilac-white ground.

color:
  ground-light: "#f5f4f7"          # end card and white studio sets
  ground-dark: ["#23242d", "#acadb0"]  # grey studio gradient under single glass objects, dark corner to light
  glyph-on-light: "#000000"        # symbols on glass over light or saturated ground
  glyph-on-dark: "#ffffff"
  sky: "#3372bf"                   # a photographed sky behind a control bar, for scale of saturation
  lift: 24                         # glass raises the ground behind it by about this many levels of 255 (sky #3372bf reads #4b8ad7 through the glass)

type:
  family: "Apple's system typeface"
  substitute: "Inter"
  weight: [400, 600]
  ui_text: sentence                # interface labels as they appear in the software

glass:
  shapes: [capsule, circle, rounded-rect]
  capsule_macro: [0.49, 0.31]      # control bar width and height as fractions of the frame in the close-ups
  button_macro: 0.20               # round button diameter, fraction of frame height
  rim: specular                    # a thin bright edge, brightest where it faces the light
  lensing: edge                    # the ground is bent most at the edge; the middle stays clear
  frost: light                     # a slight blur and lift, so the ground stays recognisable
  shadow: soft                     # a soft shadow and caustic glow under objects on the studio gradient

motion:
  content: scrolls                 # app content moves continuously under the glass in interface shots
  ground_drift_px_s: [2, 10]       # in the standalone close-ups of a control over a photograph, the photograph barely moves (3 shots, 1080p)
  morph_s: [0.6, 0.8]              # button to menu, menu back to button, button to sheet, including the settle
  overshoot: small                 # the shape passes its target by a few percent and settles once; no repeated bounce
  blob: true                       # mid-morph the glass goes soft and drop-like, and its contents blur out and back in
  minimise: on-scroll              # the tab bar shrinks to a single button and the mini player slides into its row as content scrolls
  tint: adaptive                   # symbols and glass flip between light and dark as content of the other tone passes beneath
  sheet_opacity: grows             # a sheet starts see-through and turns solid as it rises
  wordmark: glass-dissolve         # the closing wordmark resolves out of a glassy blur

time:                              # seconds
  shot_median: [2.3, 6.1]          # product video vs developer video
  first_word: [0, 13.1]            # 13 s of music and architecture before the first word in the product video

sound:
  voiceover: presenter             # a designer speaking to camera or over the visuals
  words_per_minute: [143, 144]
  music: [under, none]             # a bed about 5 dB under the voice in the product video; none in the developer video
  loudness_lufs: [-22.4, -16.0]

formats:
  landscape:
    aspect: "16:9"
    size: [1920, 1080]
    fps: 29.97
---

# Apple Liquid Glass: VIDEO.md

> Not affiliated with or endorsed by Apple. Apple, Liquid Glass and Apple's typefaces, icons, interface and footage belong to Apple.

Values in `code` refer to the tokens above. These notes cover the videos Apple made to introduce the Liquid Glass material. Apple's product films are covered by [Apple](../apple/VIDEO.md), and its kinetic-type spots are not described here.

## 1. Atmosphere

Calm, tactile and precise. The material is the subject, and the video treats it like a physical object: something you could hold up to the light. A designer explains it in a measured voice. The camera goes in close, the backgrounds are beautiful but quiet, and nothing is rushed. Most of the time it is shown working: content scrolling under it, buttons opening into menus, a bar getting out of the way. Each shot shows one behaviour of the glass.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.ground-light` | #f5f4f7 | End card, white sets |
| `color.ground-dark` | #23242d → #acadb0 | Studio gradient under single glass objects |
| `color.glyph-on-light` / `color.glyph-on-dark` | #000000 / #ffffff | Symbols on the glass |
| `color.sky` | #3372bf | A typical saturated photograph behind the glass |

- **The colour comes from behind.** The glass has almost no colour of its own. It takes its colour from the photograph under it, lifted slightly (`color.lift`).
- **Two kinds of ground.** Vivid, sunlit photographs (sky, petals, dunes) show the lensing, and a neutral grey studio gradient shows the glass as an object.
- **Light from above.** The rim (`glass.rim`) is brightest at the top edge, and objects on the gradient cast a soft shadow with a faint caustic glow underneath (`glass.shadow`).
- **Bent at the edge, clear in the middle.** The lensing is strongest at the rim (`glass.lensing`), and a light frost (`glass.frost`) keeps the ground recognisable.

## 3. Typography in Motion

- **Very little type.** Words appear only as interface labels and the occasional section label in a presenter shot.
- **Interface type** is the system typeface at its interface sizes (`type`), shown in the software rather than set as titles.
- **The wordmark** at the end of the developer video resolves out of a blurred, glassy state into crisp letters on `color.ground-light` (`motion.wordmark`).
- **Symbols** on the glass are thin line icons in `color.glyph-on-light` or `color.glyph-on-dark`, switching with the brightness of the ground.

## 4. Motion & Easing

| Use | Curve | Duration |
|---|---|---|
| Button opens into a menu, menu flows back | fast start, springy settle | `motion.morph_s` |
| Small control grows into a sheet | fast start, springy settle; the glass turns solid as it grows | `motion.morph_s` |
| Tab bar minimises | the bar narrows to one button; the mini player slides into its row | on scroll |
| Content under the glass | continuous scroll | the whole shot |
| Wordmark | blur clears into the letters | about a second |

- **The glass is in use.** In the interface shots the content keeps scrolling underneath (`motion.content`), so the lensing is always moving across the glass's edge.
- **Controls change shape rather than appear.** A menu grows out of the button that opened it and shrinks back into it, and a sheet grows out of a small control (`motion.morph_s`, measured on three morphs at 29.97 fps). The shape passes its target by a few percent and settles once (`motion.overshoot`). Halfway through, the glass goes soft and drop-like while its contents blur out and the new ones blur in (`motion.blob`).
- **It gets out of the way.** Scrolling minimises the tab bar to a single button and moves the mini player into the same row (`motion.minimise`).
- **Tint follows the content.** As a dark picture scrolls under a bar, its symbols turn white, and they turn black again over a light page (`motion.tint`).
- **Sheets thicken as they rise.** A rising sheet starts see-through and ends solid (`motion.sheet_opacity`).
- **Still close-ups for the material itself.** In the standalone close-ups of a control over a photograph, the photograph barely moves (`motion.ground_drift_px_s`), so the change you see is the lensing at the edge.
- **Real water as a reference.** Macro shots of a drop falling into still water, a glass sphere held to the light and water poured into a glass are cut against the interface.

## 5. Camera & Depth

- **Close.** Capsules, circles and rounded rectangles (`glass.shapes`) are shown large. A control bar fills about half the frame width (`glass.capsule_macro`), and a single button about a fifth of its height (`glass.button_macro`).
- **Shallow and smooth.** Slow pushes and gentle tilts across glass objects on the studio gradient. In the product video, glass numerals and icons are shown at an angle, as solid objects.
- **Presenters** stand in a warm, softly lit set and speak to camera, in a medium shot with the room out of focus.

## 6. Scenes

**A. Opening**
Bright architecture or a slow approach, often under music before the first word (`time.first_word`).

**B. Glass object**
A single capsule or disc on `color.ground-dark`, with an icon set into it, turning slowly. A fingertip may press it.

**C. Interface in motion**
A close crop on part of a screen: content scrolls under a tab bar, the bar minimises, a button opens into a menu and flows back, a control grows into a sheet.

**D. Natural reference**
Macro footage of water and glass that shows the same behaviour.

**E. Lensing close-up**
A control bar or buttons over a still full-bleed photograph, often with a magnifying loupe over text.

**F. End card**
A light ground (`color.ground-light`) with the event wordmark resolving out of a blur, or the devices lined up.

## 7. Do's and Don'ts

**Do**
- Show the glass working: content scrolling beneath it, controls opening and closing.
- Let menus and sheets grow out of the control that opened them.
- Light the glass from above with a thin bright rim.
- Let shapes behave like liquid when they change.
- Cut to real water and glass to explain the behaviour.

**Don't**
- Tint the glass with a colour of its own.
- Put glass on glass; one layer reads, two muddy each other.
- Use busy type or titles over the material.
- Use Apple's wordmark, interface, icons or typeface.

## 8. Formats & Aspect Ratios

**Landscape** (`formats.landscape`): 16:9 at 29.97 fps. A typical run: an opening (A), then the interface in motion (C) intercut with glass objects (B), natural references (D) and lensing close-ups (E), then the end card (F). Shots run a median of 2.3 seconds in the product video and 6.1 seconds in the developer video (`time.shot_median`).

**Sound** (`sound`)
- A designer narrates at 143 to 144 words a minute.
- The product video has a music bed about 5 dB under the voice, and the developer video has no music.
- `sound.loudness_lufs`: −22.4 to −16.0 LUFS.

**Aspect ratios**
These references are 16:9. Glass objects sit centred, and control bars sit across the middle of the frame in close-ups.

## 9. Agent Prompt Guide

**Quick reference**
- Clear glass capsules and circles with a thin bright rim and lensing at the edge
- Full-bleed vivid photographs or a grey studio gradient `#23242d` → `#acadb0` behind
- Content scrolls beneath; controls open into menus and sheets and flow back
- Thin line symbols that switch black or white with the ground
- Calm narration at about 144 words a minute; end on `#f5f4f7`

**Prompt**

> Read VIDEO.md and make a video introducing [product]'s glass material, following `formats.landscape`. Glass elements: [controls and shapes]. Photographs behind them: [subjects]. Natural references: [water, glass]. Narration: [lines]. End card: [wordmark].

---

Source videos: [iOS 26: Introducing Liquid Glass](https://www.youtube.com/watch?v=jGztGfRujSE) (Apple, Jun 2025) · [WWDC25: Say hello to Liquid Glass](https://www.youtube.com/watch?v=Skd4U-srK80) (Apple Developer, Jun 2025) · [WWDC25: Meet Liquid Glass](https://www.youtube.com/watch?v=IrGYUq1mklk) (Apple Developer, Jun 2025) · [WWDC25: Get to know the new design system](https://www.youtube.com/watch?v=DS2ildqCrB0) (Apple Developer, Jun 2025)
