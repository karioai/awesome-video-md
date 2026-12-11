---
name: Duolingo
spec: video.md/0.2
summary: Feature explainers from the "Duolingo 101" series. A flat cartoon character talks straight to camera in a softly blurred illustrated set, with every line captioned in bold white rounded type. When the feature is named, the set dissolves to a flat field in a feature colour and the name wipes in on a pale pill. Then the app's real screen slides in beside the character in a thick yellow frame, and the camera snaps in on the part that matters. It hard-cuts to a sky-blue end card with a "DUOLINGO 101:" tab.

color:
  sky: "#1898d6"                   # end card ground
  feather: "#66af2d"               # end card tab text and the lip under the tab
  tab: "#ffffff"                   # end card tab
  field: "#53c102"                 # feature field, centre of a radial gradient (green, 1 of 5)
  field-edge: "#337600"            # feature field, corners
  field-teal: "#00cc9b"            # a flat feature field (teal, 1 of 5)
  pill: "#d6fdb7"                  # the feature-name pill on the green field
  pill-text: "#59a502"             # its lettering
  frame: "#ffc912"                 # the frame round the phone screen (3 of 5)
  caption: "#ffffff"               # captions
  sticker: "#ff4849"               # callout stickers, with black outline and offset shadow (1 of 5)

type:
  caption:
    family: "Duolingo's rounded grotesk"
    substitute: "Nunito"
    weight: 800
    case: sentence                 # as spoken: lower case, with punctuation
    ascender: 0.055                # ascender to baseline, fraction of frame height
    x_height: 0.039
    baseline: 0.958                # fraction of frame height; centred on the frame
    words: [1, 5]                  # per caption
    shadow: soft                   # a soft drop shadow down-right (3 of 4); a thick black outline in 1
  title:
    family: "Duolingo's heavy rounded display face"
    substitute: "Nunito"
    weight: 900
    case: upper
    cap_height: 0.083              # the feature name on its pill
  tab:
    case: upper
    cap_height: 0.064              # "DUOLINGO 101:" on the end card
    left: 0.042                    # text left edge, fraction of frame width

motion:
  set_to_field_ms: 500             # the set dissolves to the feature field; the character stays
  pill_wipe_ms: 370                # the pill and its name are revealed left to right
  pill_hold_ms: 900
  pill_out_ms: 130                 # shrinks and blurs away
  screen_in_ms: 70                 # the framed screen slides in from the right, motion-blurred, with a small settle
  push_ms: 130                     # the camera snaps in on part of the screen, about 2x
  screen_change_ms: 400            # the next screen slides in; its rows fade up top to bottom
  caption_change: cut              # captions swap whole, phrase by phrase
  to_end_card: cut

time:                              # seconds
  body: [25, 62]                   # before the end card
  end_card: [5, 20]                # 3 of 5 hold 5-6 s; 2 hold 20 s
  shot_median: [0.87, 2.42]

layout:
  character_height: [0.75, 1.0]    # head and shoulders, cropped by the bottom edge
  screen: [0.55, 0.79]             # framed phone screen, left and right edges as fractions of frame width, before the push
  screen_height: 0.92
  pill: [0.07, 0.92]               # left and right, fraction of frame width
  pill_top: 0.10
  tab: [0.0, 0.425]                # end card tab, bleeding off the left edge
  tab_y: [0.081, 0.201]            # its top and bottom; the lip runs 0.023 below
  end_art: right-of-centre         # mascot, characters and globe, right of centre with a few flat clouds

sound:
  voiceover: character             # the on-screen character talks to camera, lip-synced (4 of 5)
  bed: music
  loudness_lufs: [-16.1, -11.6]

formats:
  landscape:
    aspect: "16:9"
    size: [1920, 1080]
    fps: [29.97, 30]
    duration_s: [30, 72]
---

# Duolingo: VIDEO.md

> Not affiliated with or endorsed by Duolingo. Duolingo's name, Duo and its other characters, fonts, app screens and footage belong to their owners.

Values in `code` refer to the tokens above. These notes cover the "Duolingo 101" feature explainers. Duolingo's other recent spots use 3D plush puppets in built sets, and are not described here.

## 1. Atmosphere

Chatty, quick and a bit theatrical. One of the app's cartoon characters explains a feature to the viewer as if letting them in on a secret, pulls faces between lines, and gets a joke in before the end. The app itself is the proof: real screens, shown big, framed like a phone and pushed into. Everything is bright and flat, and nothing waits around. A cut or a move comes every second or two.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.sky` | #1898d6 | End card ground |
| `color.feather` / `color.tab` | #66af2d / #ffffff | End card tab: green capitals on a white tab with a green lip |
| `color.field` → `color.field-edge` | #53c102 → #337600 | Green feature field, brightest in the middle |
| `color.field-teal` | #00cc9b | A flat teal field for a different feature |
| `color.pill` / `color.pill-text` | #d6fdb7 / #59a502 | Feature-name pill on the green field |
| `color.frame` | #ffc912 | The frame round the phone screen |
| `color.sticker` | #ff4849 | Red callout stickers |

- **Flat colour, no texture.** Characters, sets and graphics are flat shapes with soft shading at most.
- **Sets are blurred** like a shallow depth of field, so the sharp character and screen stand in front.
- **Each feature gets a field colour.** Green for one, teal for another. The field fills the frame behind the character while the feature is on screen.
- **Things sit on a lip.** The end card tab and the pill have a darker or brighter strip under them, like the app's buttons.

## 3. Typography in Motion

- **Captions** (`type.caption`): bold rounded sans in `color.caption`, sentence case as spoken, centred at the bottom (`type.caption.baseline`), one phrase of a few words at a time (`type.caption.words`). They swap whole with each phrase (`motion.caption_change`). A soft shadow keeps them readable over light and dark; one video uses a thick black outline instead. When stickers fill the lower frame, the caption moves to the top.
- **The feature name** (`type.title`): heavy rounded capitals in `color.pill-text` on a wide `color.pill`, near the top of the frame (`layout.pill`). It wipes in left to right (`motion.pill_wipe_ms`), drifts slowly larger while it holds (`motion.pill_hold_ms`), then shrinks away with blur (`motion.pill_out_ms`).
- **Stickers**: short claims in white rounded capitals on `color.sticker` blocks with a black outline and an offset black shadow, slightly tilted and bleeding off the right edge, popped on one after another.
- **End card tab**: "DUOLINGO 101:" in `color.feather` capitals on the white tab (`type.tab`), which bleeds off the left edge (`layout.tab`, `layout.tab_y`) above a green lip.

## 4. Motion & Easing

| Use | Curve | Duration |
|---|---|---|
| Set to feature field | dissolve | `motion.set_to_field_ms` |
| Pill in | wipe, left to right | `motion.pill_wipe_ms` |
| Pill out | shrink with blur | `motion.pill_out_ms` |
| Screen in | fast slide from the right, slight settle | `motion.screen_in_ms` |
| Push on the screen | snap, about 2× | `motion.push_ms` |
| Next screen | slide in, rows fade up | `motion.screen_change_ms` |
| Captions, end card | hard cut | 1 frame |

- **Fast and blurred.** Graphics arrive in a few frames with motion blur and a small settle, rather than easing in gently.
- **The character never stops.** Lip-sync, blinks and expression changes keep going through holds and behind graphics, and the character shuffles aside when a screen comes in.
- **The camera does the explaining.** After the screen lands, the frame snaps in on the button, word or line being described, then the next screen slides in.

## 5. Camera & Depth

- **Two planes.** The character is the front layer, cropped at the shoulders (`layout.character_height`). The screen, the pill or the set sits behind.
- **The set is blurred**, the field is flat, and nothing else carries depth.
- **The screen** is the app's real interface, shown upright and large in `color.frame` (`layout.screen`), sometimes three screens side by side on a sky with flat clouds.

## 6. Scenes

**A. Character in the set**
Head and shoulders, talking to camera, set blurred behind, captions running. Reaction close-ups and gags (a thought bubble, a dramatic zoom) are cut in between lines.

**B. Feature field and pill**
The set dissolves to the feature's field colour, the character stays, and the feature's name wipes in on its pill (2 of 5).

**C. Screen beside the character**
The framed screen slides in at the right, the character moves left, and the camera pushes into the part being described. New screens slide in as the narration moves on (3 of 5).

**D. Stickers**
Red stickers pop on over a screen to make a short claim, such as what changed and for whom (1 of 5).

**E. End card**
Hard cut to `color.sky`, the tab top left, mascot, characters and a globe right of centre, held 5 or 20 seconds (`time.end_card`; 5 of 5).

## 7. Do's and Don'ts

**Do**
- Let one character talk to the viewer, with a joke near the end.
- Caption every line, a phrase at a time.
- Show the real interface, framed and big, and push into it.
- Keep moves fast with a little blur and settle.
- Hard-cut to the same end card every time.

**Don't**
- Leave the character still while graphics play.
- Ease graphics in slowly or float them about.
- Put long sentences on screen; captions are a phrase each.
- Use Duo or Duolingo's other characters, fonts, app screens or the "Duolingo 101" name.

## 8. Formats & Aspect Ratios

**Landscape** (`formats.landscape`): 16:9 at 30 fps, 30 to 72 seconds including the end card, 25 to 62 of them before it (`time.body`). Median shots run under a second to about 2.4 seconds (`time.shot_median`). A typical run: the character in the set (A), the feature on its field (B), screens with pushes (C) and maybe stickers (D), back to the character for a joke, then the end card (E).

**Sound** (`sound`)
- The character is the voiceover (4 of 5), in a broad comic voice, lip-synced.
- A music bed sits under the voice.
- `sound.loudness_lufs`: loud, −16.1 to −11.6 LUFS.

**Aspect ratios**
These references are 16:9. Captions sit bottom centre; the pill and the tab sit in the top quarter; the character takes the left half when a screen is in.

## 9. Agent Prompt Guide

**Quick reference**
- One flat cartoon character talks to camera in a blurred illustrated set
- White bold rounded captions, a phrase at a time, bottom centre
- Feature name: heavy rounded caps on a pale pill, wiped in over a flat feature-colour field
- Real app screen in a thick yellow frame, sliding in fast from the right; snap push-ins
- Hard cut to a sky-blue `#1898d6` end card with a white series tab

**Prompt**

> Read VIDEO.md and make a feature explainer for [app], following `formats.landscape`. Character: [an original character, its set]. Script: [the character's lines, a gag near the end]. Feature: [name, field colour]. Screens: [the app screens to show and the part of each to push into]. End card: [series name for the tab, mascot].

---

Source videos: [This Duolingo Feature Is Now Free](https://www.youtube.com/watch?v=qHGNeQkuqD0) (Jan 2026) · [The Hidden Duolingo Feature You're Missing](https://www.youtube.com/watch?v=ErQq5yKSLh4) (Feb 2026) · [How to Play Chess With Friends on Duolingo](https://www.youtube.com/watch?v=owYs_rCKxNA) (Mar 2026) · [Duolingo Unlocks Advanced Language Content](https://www.youtube.com/watch?v=B1QJlun36eU) (Apr 2026) · [What is the Duolingo English Test?](https://www.youtube.com/watch?v=u811uD75s0o) (Dec 2025)
