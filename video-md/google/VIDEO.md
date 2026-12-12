---
name: Google
spec: video.md/0.2
summary: Material motion. Bright white or pastel grounds lit by one big soft colour orb. Words don't simply appear; they condense out of the orb in its colour and settle to ink, smear in on motion blur, or swell from thin to heavy. Shapes are soft and squishy; a chat bubble flips up from a sliver, then swells into a pill with a spring. Each feature gets its own colour, and every beat is one short phrase, centred and large.

color:
  white: "#ffffff"                 # main ground
  ink: "#1c2024"                   # settled type (measured #1c2024 to #211f21)
  accent-blue: "#5577da"           # type still condensing out of a blue orb
  # Feature tints and orbs, one pair per section
  orb-blue: "#aec4fd"              # measured #82adf0 to #aec4fd
  tint-green: "#e2f1e0"            # ground corner, measured #cde5cb to #e2f1e0
  orb-orange: "#e7af8b"
  tint-pink: "#fee8f0"
  pink-deep: "#fdb7d0"
  tint-lavender: "#ddd4eb"
  orb-violet: "#d496f7"
  bubble: "#dde6fb"                # chat bubble fill

type:
  family: "Google Sans Flex"
  substitute: "Figtree"
  weight: [300, 900]               # the weight itself animates
  case: sentence
  statement:
    cap_height: [0.105, 0.15]      # fraction of frame height
    width: [0.57, 0.74]            # fraction of frame width
    center_y: 0.5
    color: ink
    lines: [1, 2]
  giant:
    line_height: 0.63              # ascender to descender; one word that overflows the frame ("swipe", "NICE")
  legal:
    line_height: 0.01              # fine print, centred near the bottom

orb:
  diameter: [0.6, 1.0]             # fraction of frame height; a radial glow, no edge
  drift: true                      # it slides across as the word forms
  per_section: true                # each feature gets its own colour

reveal:                            # how a word arrives; one per beat
  condense_ms: 1100                # letters form left to right out of the orb, blurred and in its colour, then settle to ink
  smear_ms: 300                    # the word slides in on heavy horizontal motion blur
  weight_morph_ms: [600, 1000]     # thin to black (or black to thin), sometimes with a gradient fill and grain
  word_stagger_ms: [200, 350]      # words of a phrase one at a time
  exit: blur                       # words leave by blurring out and shrinking, or by a cut

bubble:                            # chat bubbles and pill buttons
  flip_ms: 300                     # starts as a thin sliver, turns face-on as a circle
  grow_ms: 800                     # circle stretches into a pill as the text types
  overshoot: 0.05                  # settles with about 5% bounce
  tilt_deg: [-12, 12]              # bubbles sit tilted, stacked, slightly 3D

shapes:
  library: [pill, circle, squircle, scallop, cookie, flower, burst]
  morph: true                      # shapes change into one another
  spring: true

sticker:                           # 3D emoji or icons popping round a word
  count: [3, 5]
  pop_ms: 300

time:
  beat_s: [1.2, 3.0]               # one phrase per beat
  section_s: [4, 10]               # one feature, one colour
  transition: blur                 # sections dissolve through blur and the orb, rarely a hard cut

end:
  lockup: true                     # wordmark and mark centred, held 2 to 4s

sound:
  voiceover: none
  music: "one produced track, type lands on its accents"

formats:
  feature:
    aspect: "16:9"
    size: [1920, 1080]
    fps: [24, 60]
    duration_s: [38, 65]
---

# Google: VIDEO.md

> Not affiliated with or endorsed by Google. Google, Android, Material, their marks and fonts belong to Google.

This is Google's Material motion language as its own feature videos use it: pure motion graphics, not filmed ads. Values in `code` refer to the tokens above.

## 1. Atmosphere

Bright, soft and bouncy. Everything feels physical: letters condense like vapour, bubbles inflate, buttons squish. It's playful, but it never gets loud. The ground stays white or pastel, there's one colour at a time, and one short phrase holds the centre. The energy comes from how things arrive, not from how much is on screen.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.white` | #ffffff | Main ground |
| `color.ink` | #1c2024 | Settled type |
| `color.accent-blue` | #5577da | Letters still forming out of a blue orb |
| `color.orb-blue` / `color.tint-green` / `color.orb-orange` / `color.tint-pink` / `color.tint-lavender` | #aec4fd / #e2f1e0 / #e7af8b / #fee8f0 / #ddd4eb | One per feature section |
| `color.pink-deep` / `color.orb-violet` | #fdb7d0 / #d496f7 | Deeper ends of the pink and lavender sections |
| `color.bubble` | #dde6fb | Chat bubbles |

- **One colour per section** (`orb.per_section`). A feature's colour shows as a soft radial orb (`orb.diameter`) on white, or tints the whole ground.
- **The orb is light, not a shape.** It has no edge, drifts as the word forms (`orb.drift`), and carries the word's colour until it settles.
- Product colour comes in through screenshots, emoji and UI. The type itself ends in `color.ink`.

## 3. Typography in Motion

- **One variable family** (`type.family`, or `type.substitute`), and its weight is part of the motion (`type.weight`). Sentence case (`type.case`).
- **Statements** (`type.statement`): one or two short lines, centred, capitals 10.5–15% of frame height. A phrase may be split across beats ("New features / just dropped", "Share with just a tap / with Quick Share").
- **Ways a word arrives**, one per beat (`reveal`):
  - It condenses out of the orb, left to right: blurred, in the orb's colour (`color.accent-blue`), then sharp ink (`reveal.condense_ms`).
  - It smears in on heavy horizontal motion blur (`reveal.smear_ms`).
  - Its weight swells from thin to black, or relaxes the other way, sometimes filling with a gradient and grain (`reveal.weight_morph_ms`).
  - Its words land one at a time (`reveal.word_stagger_ms`).
- **Type gets physical.** A line bends on a curve or tilts in 3D ("now in 3D"), letters bob along a wave, and a word repeats into a field of copies ("more more more"). One word can grow until it overflows the frame (`type.giant`).
- **Exits blur out** (`reveal.exit`).
- **Fine print** sits centred near the bottom, very small (`type.legal`).

## 4. Motion & Easing

| Use | How | Duration |
|---|---|---|
| Word condensing from the orb | blur clears left to right, colour to ink | `reveal.condense_ms` |
| Word smearing in | horizontal motion blur | `reveal.smear_ms` |
| Weight morph | thin ↔ black | `reveal.weight_morph_ms` |
| Bubble arriving | sliver flips to a circle, then stretches to a pill | `bubble.flip_ms` + `bubble.grow_ms` |
| Shapes, buttons, stickers | spring, about 5% overshoot | `sticker.pop_ms` |
| Section to section | blur dissolve through the orb (`time.transition`) | about 0.3s |

Everything has springs. Bubbles and buttons overshoot and settle (`bubble.overshoot`), shapes morph into one another (`shapes.morph`, `shapes.spring`), and stickers pop with a bounce.

## 5. Camera & Depth

- **Flat ground, soft 3D objects.** Bubbles, phones and cards tilt in 3D (`bubble.tilt_deg`) and float over the flat ground with soft shadows. The camera stays still.
- **UI is a prop.** Phones and screenshots fly in tilted, stack and slide, always on the white or tinted ground, never full frame for long.
- **Shapes** come from one soft family (`shapes.library`): pills, circles, squircles, scallops, cookies, flowers, bursts.
- **Stickers** (`sticker.count`): 3D emoji or icons pop in around a word and hold.

## 6. Scenes

**A. Open**
The product name condenses out of a coloured orb, and the mark pops up under it.

**B. Headline**
"New features just dropped": the words land one at a time, centred.

**C. Feature**
For each feature, a section in its own colour (`time.section_s`). The phrase arrives one way, then the feature is shown as a prop: a phone sliding in, bubbles inflating, a button squishing, stickers popping.

**D. Flourish**
One beat of pure type: a weight morph, a field of repeated words, or a giant word overflowing the frame.

**E. End**
The wordmark and mark, centred on white, held (`end.lockup`).

## 7. Do's and Don'ts

**Do**
- Keep the ground white or pastel, with one soft colour orb per section.
- Give every beat one short phrase, centred and large.
- Animate how type is made: condensing, smearing, swelling in weight.
- Make shapes squishy and springy; bubbles inflate, buttons squash.
- Tilt the props in soft 3D and keep the camera still.
- Dissolve between sections through blur.

**Don't**
- Use hard-edged colour blocks or gradients with visible edges.
- Pop type in flat with a plain fade.
- Use stiff, linear moves; everything springs.
- Crowd the frame. It's one phrase, one colour and one prop at a time.
- Use Google's or Android's marks, the bugdroid, or Google's fonts.

## 8. Formats & Aspect Ratios

**Feature video** (`formats.feature`): 16:9, 38 to 65 seconds. An open (A), a headline (B), three to five feature sections (C) with a flourish (D) between them, and the end (E). Beats run `time.beat_s`.

**Sound** (`sound`)
- One produced track, music only (`sound.music`, `sound.voiceover`).

**Aspect ratios**
These references are 16:9. Statements stay centred and are sized by cap height against frame height.

## 9. Agent Prompt Guide

**Quick reference**
- White or pastel ground; one soft radial orb per section (blue `#aec4fd`, green, orange `#e7af8b`, pink, lavender); ink `#1c2024`
- One short phrase per beat, centred, capitals 10.5–15% of frame height
- Words condense out of the orb (blurred, in its colour, then ink, about 1.1s), smear in on motion blur, or swell in weight
- Bubbles flip up from a sliver and inflate into pills with a small spring; buttons squish; stickers pop
- Props tilt in soft 3D; the camera stays still; sections dissolve through blur
- End on the wordmark and mark on white

**Prompt**

> Read VIDEO.md and make a feature video for [product], following `formats.feature`. Features, each with a short phrase and a colour: [3 to 5]. The prop for each: [bubble, button, phone, shapes]. One flourish word: [word]. End: [wordmark].

---

Source videos: [New Android Drop: Tap to share, video maker, 3D emoji](https://www.youtube.com/watch?v=Qc610hdFbno) (Dec 2026) · [A Design Refresh That Looks Fresh, September ’25 Pixel Drop](https://www.youtube.com/watch?v=yPG0LCQF87s) (Sep 2025) · [Introducing: Material 3 Expressive](https://www.youtube.com/watch?v=n17dnMChX14) (May 2025)
