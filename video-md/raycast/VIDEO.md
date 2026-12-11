---
name: Raycast
spec: video.md/0.2
summary: Two worlds cut hard against each other. A host talks to camera from a warm, lamp-lit room, jump-cutting between a medium and a tight framing; the product lives in a cold black-and-white world, as still screen recordings over a monochrome wallpaper of light streaks, silk folds or a grey nebula. Colour belongs to the product, never to the backdrop or the type. The teaser drops the host, glides a camera through the UI to music, and ends on monospace labels and a small white mark on black.

color:
  black: "#000000"                 # title cards, labels, end card
  ink: "#ffffff"                   # all type
  ui-dark: "#101011"               # the product's own dark window fill, sampled from one cutaway
  backdrop-dark: "#030303"         # the wallpaper behind the windows runs from this...
  backdrop-light: "#f9f9f9"        # ...to this, through greys only (saturation 0.001 to 0.003)
  room-shadow: "#190e0d"           # the host's room, sampled: warm darks...
  room-mid: "#6c4e42"
  room-light: "#c8c3ba"            # ...to warm off-white highlights
  product-red: "#e9001c"           # Raycast red, only on product surfaces (website hero, app icon, marks)

type:
  title:
    family: "a neutral grotesque"
    substitute: "Inter"
    weight: [300, 800]             # light ("Public Beta") to heavy ("End of April")
    cap_height: [0.08, 0.14]       # fraction of frame height
    color: ink
    align: [center, left]
  overlay:                         # words set beside the host
    family: "a neutral grotesque"
    substitute: "Inter"
    line_height: [0.055, 0.07]     # fraction of frame height per line
    color: ink
  label:                           # the teaser's closing labels
    family: "a monospace"
    substitute: "JetBrains Mono"
    weight: 400
    case: upper
    cap_height: 0.029
    color: ink

time:                              # milliseconds
  label_tick: 400                  # each "NEW  <feature>" label replaces the last
  label_close: 800                 # the gap between "NEW" and the name closes up
  mark_hold: [1300, 5500]          # small mark on black at the end of the teaser, launch and story videos (teaser 1900)

layout:
  host:
    face_x: 0.47                   # face centre, fraction of frame width (0.46 to 0.48)
    face_y: 0.27                   # fraction of frame height
    face_height: [0.25, 0.38]      # medium framing ~0.27, tight ~0.35
  window:
    width: [0.26, 0.5]             # a whole window in a cutaway, fraction of frame width (median ~0.44)
  label:
    gap: 0.17                      # between "NEW" and the feature name, fraction of frame width
  mark_height: [0.085, 0.11]       # fraction of frame height

legibility:
  min_text: 0.02                   # smallest UI text a cropped-in cutaway is about, fraction of frame height

camera:
  cutaway: still                   # windows and wallpaper hold still; only the UI moves (74 to 98% of frames static, median per video)
  teaser:
    glide_peak: [0.5, 0.7]         # frame widths per second at the fastest point of a move
    push: [1.1, 1.2]               # scale reached by a slow push within a shot

sound:
  announcement:
    voiceover: host
    loudness_lufs: [-14.6, -14.1]  # 6 of 6, true peak about -1 dB
  teaser:
    voiceover: none
    tempo_bpm: 129
    loudness_lufs: -13.2
  story:
    voiceover: narrator
    loudness_lufs: -16.4

formats:
  announcement:
    aspect: "16:9"
    size: [1920, 1080]
    fps: 24
    duration_s: [160, 380]
    shot_s: [4.1, 4.6]             # median per video
    host_share: [0.41, 0.73]       # fraction of running time on the host
    host_shot_s: [3.5, 6.4]
    cutaway_shot_s: [2.9, 4.9]
  teaser:
    aspect: "16:9"
    fps: 30
    duration_s: 39
    shot_s: 2.2
  launch:
    aspect: "16:9"
    fps: 24
    duration_s: 84
    shot_s: 2.2
---

# Raycast: VIDEO.md

> Not affiliated with or endorsed by Raycast. Raycast's name, logo, product UI and fonts belong to Raycast.

Values in `code` refer to the tokens above.

## 1. Atmosphere

Two moods, cut hard against each other. The person is warm: a host in a lamp-lit room full of shelves, objects and a laptop, talking straight to camera like a friend showing you something. The product is cold and graphic: screen recordings in black and white, sitting still over a wallpaper of light streaks, silk folds or a grey nebula. The contrast does the branding. Nothing is decorated; colour only shows up where the product itself has it.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.black` | #000000 | Title cards, label cards, end card |
| `color.ink` | #ffffff | Every piece of type |
| `color.ui-dark` | #101011 | The product's own dark windows |
| `color.backdrop-dark` → `color.backdrop-light` | #030303 → #f9f9f9 | The wallpaper behind windows, greys only |
| `color.room-shadow` / `-mid` / `-light` | #190e0d / #6c4e42 / #c8c3ba | The host's room: tungsten lamps, warm shadow |
| `color.product-red` | #e9001c | Raycast red, on product surfaces only |

- **Cutaways are monochrome.** The wallpaper behind the product is pure grey (measured saturation 0.001 to 0.003): black with soft white streaks, black silk folds, or a grey nebula with stars. Light and dark product windows both appear on it.
- **The host's room is warm.** Practical lamps, a warm cast on the walls, deep warm shadows. It is the only warm colour in the video.
- **Colour comes from the product.** App icons, emoji, a red product mark, a website hero: the colour is in what's shown, never in the backdrop, the type or a grade.
- Title and label cards are white type on pure black.

## 3. Typography in Motion

- **Type names things.** The host does the talking; words appear to name a section, a status or a feature.
- **Title cards** (`type.title`): white grotesque on black, sometimes over a blurred, darkened UI. Size and weight vary with the job: a heavy centred line for a date ("End of April"), a light line beside an app icon for a status ("Public Beta"), a left-aligned grey two-liner for a section ("Snippets & Quicklinks").
- **Overlays on the host** (`type.overlay`): short white words set in the empty side of the frame beside the host, a single line or a stacked list of three.
- **Teaser labels** (`type.label`): tiny white monospace capitals on black, "NEW" on the left and a feature name on the right, `layout.label.gap` apart and centred as a pair. A new name replaces the last every `time.label_tick`. On the last one the gap closes over `time.label_close` into one phrase ("NEW RAYCAST"), and a second line ("COMING 2026") appears under it.
- **Typing is real.** Text in the product is typed at human speed and rhythm (100 to 400ms between characters), because it is a screen recording.

## 4. Motion & Easing

| Use | Curve | Duration |
|---|---|---|
| Host ↔ cutaway | hard cut | 1 frame |
| Host ↔ host | hard cut that changes framing size | 1 frame |
| Teaser camera glide | ease in, fast middle, ease out | most of the shot |
| Teaser label change | hard swap | every `time.label_tick` |
| Teaser label gap closing | slide together | `time.label_close` |

- **Announcements:** every transition is a hard cut (72 of 72 host-to-cutaway changes measured in four of the videos). In the cutaways the camera holds still (`camera.cutaway`); the motion is the product working: typing, lists filling, a pointer clicking.
- **Teaser:** the opposite. The camera is always moving, gliding from one part of the UI to the next, accelerating to `camera.teaser.glide_peak` and settling, sometimes pushing in slowly (`camera.teaser.push`). Once, a tile pulls back to become a small pill in the middle of the frame.

## 5. Camera & Depth

- **The host** is centred (`layout.host.face_x`), eyes high in frame (`layout.host.face_y`), a desk and laptop in the foreground, a shallow-focus room behind. Every cut between two host shots switches framing between medium and tight (`layout.host.face_height`), so takes can be joined without a visible jump.
- **Cutaways** show either a whole window (`layout.window.width`) floating on the wallpaper, or a crop so close that the window runs off the frame and a single control fills it. Cropped UI stays readable (`legibility.min_text`).
- **Flat.** No 3D; windows face the camera.

## 6. Scenes

**A. Host to camera**
The host at the desk in the warm room, medium or tight, talking. Hard cut to the next framing or to a cutaway.

**B. Product cutaway**
A screen recording of the product on the monochrome wallpaper: a whole window, or a tight crop on the part being described. The camera holds; the UI does the moving.

**C. Title card**
White type on black, or over a darkened, blurred UI, naming a section, a date or a status.

**D. Overlay**
White words beside the host while they keep talking: a feature name, or a list of three.

**E. Teaser glide**
No host. Music. The camera moves through the product on black silk: a huge search bar with a blinking cursor, a word typed in, results, a grid, a tile shrinking into a small pill, a status toast.

**F. Label run**
Cut to black on a musical hit. "NEW  <feature>" labels tick by over the decaying tail of the music, close into the product name, add a date line.

**G. End mark**
The mark, small and white, alone and centred on black (`layout.mark_height`), held for `time.mark_hold`. Used by the teaser, the launch and the story video; announcements have no end card and end on the host.

## 7. Do's and Don'ts

**Do**
- Cut hard between the warm host and the cold product.
- Keep the backdrop behind the product grey, and let colour come only from the product.
- Hold the camera still on screen recordings and let the UI move.
- Change framing size on every host-to-host cut.
- Set type in white, and use it sparingly.

**Don't**
- Grade the product world warm or the host's room cold.
- Use dissolves, wipes or animated transitions between shots.
- Add colour to the wallpaper, the type or the title cards.
- Use Raycast's logo, product UI or wallpapers.

## 8. Formats & Aspect Ratios

**Announcement** (`formats.announcement`): 16:9 at 24fps, about 2.5 to 6.5 minutes. The host carries it (`sound.announcement.voiceover`), on screen for `formats.announcement.host_share` of the running time, cutting to product cutaways (B), with the odd title card (C) and overlay (D). Opens on the host (6 of 6) and ends on the host (5 of 6; the other adds half a second of black), with no end card. 6 of 9 videos.

**Teaser** (`formats.teaser`): 16:9, 39 seconds, music only at `sound.teaser.tempo_bpm`. Scenes E, F, G: the camera glides through the product for about 28 seconds, the music hits as it cuts to black, the labels tick over its tail, and the mark closes it. 1 video.

**Launch** (`formats.launch`): a short hardware launch, 84 seconds. A host introduces the product, with fast macro shots of it in hands and on a desk, an overlay naming a feature, and a URL over the host before a lockup on black. 1 video.

**Story**: a narrated letter (`sound.story.voiceover`) over archive and found footage, ending on two short lines of serif type and the mark. 1 video.

**Sound** (`sound`)
- Announcements are voice-led and very consistent: `sound.announcement.loudness_lufs` across all six, true peak about -1 dB.
- The teaser has no voice (`sound.teaser`); its music runs under the glide, drops away for about a second, hits on the cut to black, and decays under the labels and the mark.
- The narrated story video sits quieter, at `sound.story.loudness_lufs`.

**Aspect ratios**
These references are 16:9. Keep the host centred and the overlays in the empty side of the frame; title cards and labels stay centred.

## 9. Agent Prompt Guide

**Quick reference**
- Two worlds: a warm lamp-lit host to camera, and the product as still screen recordings on a black-and-white wallpaper
- Hard cuts only; host-to-host cuts change framing size
- Colour only from the product; type white, on black or beside the host
- Teaser: camera glides through the UI on black silk, music hit, monospace "NEW  <feature>" labels every 400ms, small white mark on black
- Announcements land at about -14 LUFS

**Prompt**

> Read VIDEO.md and make a [announcement | teaser] for [product], following `formats.[announcement | teaser]`. Features to show, one per cutaway or glide: [list]. Section titles: [list]. For a teaser, the labels: [NEW feature, ...], then [product name] and [date or URL].

---

Source videos: [A New Start | Raycast for Windows](https://www.youtube.com/watch?v=QTcUR5BjN2M) (Nov 2025) · [New Raycast. Coming 2026](https://www.youtube.com/watch?v=Mi173xGb0ZA) (Dec 2025) · [The new Raycast is coming in...](https://www.youtube.com/watch?v=NdHfTOaK5SY) (Feb 2026) · [Raycast for iOS: What's New?](https://www.youtube.com/watch?v=x0UTzao3-5o) (Apr 2026) · [It's out](https://www.youtube.com/watch?v=uJ70iGerYzE) (May 2026) · [Introducing the NuPhy × Raycast Keyboard](https://www.youtube.com/watch?v=73pdeHCGerA) (Aug 2026) · [New in Raycast AI: Automations, Projects and a new Harness](https://www.youtube.com/watch?v=ucVSAI2gnro) (Sep 2026) · [Introducing Raycast MCP](https://www.youtube.com/watch?v=c7ZVocz4sag) (Nov 2026) · [Raycast can now use your browser for you](https://www.youtube.com/watch?v=mBZ6RCz3t8g) (Nov 2026)
