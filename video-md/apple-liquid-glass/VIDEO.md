---
name: Apple Liquid Glass
spec: video.md/0.2
summary: How Apple shows its Liquid Glass material on video. Clear capsules and discs of glass float over full-bleed photographs and soft grey studio gradients. The edge of the glass bends the picture behind it, and a bright rim catches the light. The ground holds almost still while the glass slides, swells and splits over it. Macro shots of real water and glass alternate with the interface. Narration is calm and unhurried. The videos end on a pale lilac-white ground.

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
  ground_drift_px_s: [2, 10]       # how fast the photograph moves behind the glass (3 shots, 1080p)
  glass_moves: true                # the glass slides, swells and morphs; the ground holds
  morph: liquid                    # shapes merge and split like drops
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

Calm, tactile and precise. The material is the subject, and the video treats it like a physical object: something you could hold up to the light. A designer explains it in a measured voice. The camera goes in close, the backgrounds are beautiful but quiet, and nothing is rushed. Each shot shows one property of the glass: how it bends light, how it lifts what's behind it, how it moves.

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
| Glass over a photograph | the glass slides slowly; the ground holds | the whole shot |
| Press | the glass swells and settles | short spring |
| Split and merge | drops neck, separate and rejoin | about a second |
| Wordmark | blur clears into the letters | about a second |

- **Hold the ground, move the glass** (`motion.glass_moves`). Behind a control bar the photograph moves only 2 to 10 pixels a second (`motion.ground_drift_px_s`), so the change you see is the lensing at the glass's edge.
- **Liquid, not mechanical.** Shapes swell when touched, drip, split into smaller drops and merge back (`motion.morph`).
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

**C. Lensing**
A control bar or buttons over a full-bleed photograph. The photograph changes under the glass, and the glyphs switch from dark to light as the ground changes.

**D. Natural reference**
Macro footage of water and glass that shows the same behaviour.

**E. In the product**
The material on a device: tab bars, controls, a magnifying loupe over text.

**F. End card**
A light ground (`color.ground-light`) with the event wordmark resolving out of a blur, or the devices lined up.

## 7. Do's and Don'ts

**Do**
- Show the glass over vivid photographs so the lensing reads.
- Keep the ground still and move the glass.
- Light the glass from above with a thin bright rim.
- Let shapes behave like liquid when they change.
- Cut to real water and glass to explain the behaviour.

**Don't**
- Tint the glass with a colour of its own.
- Put glass on glass; one layer reads, two muddy each other.
- Use busy type or titles over the material.
- Use Apple's wordmark, interface, icons or typeface.

## 8. Formats & Aspect Ratios

**Landscape** (`formats.landscape`): 16:9 at 29.97 fps. A typical run: an opening (A), glass objects (B) and lensing shots (C) intercut with natural references (D) and the product (E), then the end card (F). Shots run a median of 2.3 seconds in the product video and 6.1 seconds in the developer video (`time.shot_median`).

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
- The ground holds still; the glass slides, swells, splits and merges
- Thin line symbols that switch black or white with the ground
- Calm narration at about 144 words a minute; end on `#f5f4f7`

**Prompt**

> Read VIDEO.md and make a video introducing [product]'s glass material, following `formats.landscape`. Glass elements: [controls and shapes]. Photographs behind them: [subjects]. Natural references: [water, glass]. Narration: [lines]. End card: [wordmark].

---

Source videos: [iOS 26: Introducing Liquid Glass](https://www.youtube.com/watch?v=jGztGfRujSE) (Apple, Jun 2025) · [WWDC25: Say hello to Liquid Glass](https://www.youtube.com/watch?v=Skd4U-srK80) (Apple Developer, Jun 2025) · [WWDC25: Meet Liquid Glass](https://www.youtube.com/watch?v=IrGYUq1mklk) (Apple Developer, Jun 2025) · [WWDC25: Get to know the new design system](https://www.youtube.com/watch?v=DS2ildqCrB0) (Apple Developer, Jun 2025)
