---
name: Stripe
spec: video.md/0.2
summary: Kinetic type on deep aubergine. Short phrases land one word at a time in a clean sans, the key words filled with violet, pink and peach gradients, cut hard on the beat between full-bleed gradient cards and crisp product UI. Soft glows bloom from the top of the frame, and everything keeps easing slowly away after it lands.
references:
  - "Tune in to Stripe Sessions 2026 (Apr 2026): https://www.youtube.com/watch?v=FWUG84JLQ8M"
  - "Stripe Sessions 2026 keynote in 12 minutes (2026): https://www.youtube.com/watch?v=8F4XyWYqZi8"
  - "DEMO: Workflows (May 2025): https://www.youtube.com/watch?v=sH9I_4tuhnI"
  - "DEMO: Global payouts (May 2025): https://www.youtube.com/watch?v=ZSLx-lJGXeE"
  - "Stripe Sessions 2024 | Payments updates (Apr 2024): https://www.youtube.com/watch?v=7CjdgmJEkys"
  - "Stripe Sessions 2024 | Recap of 50+ product updates (Apr 2024): https://www.youtube.com/watch?v=TPCh7oxG1f4"

color:
  night: "#211935"                 # reel background
  title-night: "#1d013a"           # demo title cards
  slide-night: "#10002c"           # event slides
  ink: "#ffffff"
  violet: "#a341d0"
  orchid: "#e166c5"
  peach: "#fec2aa"
  coral: "#f35a6e"
  pink: "#db5aa6"
  purple: "#ac51cf"
  periwinkle: "#7f74ff"
  lilac: "#bc9cff"
  blush: "#fac4ff"
  glow-peach: "#ec999b"
  glow-magenta: "#c26fc2"
  gold: "#f5d162"                  # demo titles
  lavender: "#decfdc"              # demo subtitles
  new: "#fccc3f"                   # "New" pill
  ribbon-blue: "#1136f2"
  ribbon-orange: "#fc8432"
  ribbon-pink: "#f96595"

gradient:
  text: [violet, orchid]           # key words, left to right
  text-warm: [ink, peach]          # display words, left to right
  card-sunset: [coral, pink, purple]
  card-periwinkle: [periwinkle, lilac, blush]
  glow: [glow-peach, glow-magenta, night]    # blooms from the top of the frame
  ribbons: [ribbon-blue, lilac, ribbon-pink, ribbon-orange]   # event backgrounds

type:
  statement:
    family: "Söhne"
    substitute: "Inter"
    weight: 600
    case: sentence
    cap_height: 0.13               # fraction of frame height; 0.1 to 0.15 by phrase length
    color: ink
  display:
    inherits: statement
    case: upper
    cap_height: 0.21
  product:
    inherits: statement
    cap_height: 0.08
  title:
    inherits: statement
    cap_height: 0.19
    color: gold
  subtitle:
    inherits: statement
    cap_height: 0.045
    color: lavender
  ui:
    inherits: statement
    weight: 400

pointer:
  shape: system                    # arrow, and a hand over anything clickable
  height: 0.037                    # fraction of frame height

card:
  fill: frosted_white              # translucent white; the gradient behind shows through
  radius: small
  shadow: soft

time:                              # milliseconds
  word_in: 600                     # a word rising into place
  word_gap: 340                    # the next word joins once the line has re-centred
  recentre: 340                    # the line sliding to stay centred as words join
  track_in: 400                    # a single word tightening its letter spacing
  card_in: 400
  card_stagger: 130
  wipe: 620
  phrase: [1200, 1600]             # each phrase holds this long before the cut

ease:
  word: "cubic-bezier(0.25, 0.9, 0, 1)"          # words, cards and letters arriving
  shift: "cubic-bezier(0.31, 0.38, 0.41, 1)"     # the line re-centring
  wipe: "cubic-bezier(0.54, 0.26, 0.38, 1)"      # title cards sweeping across
  drift: linear

motion:
  word_rise: 0.1                   # fraction of frame height, from below
  card_rise: 0.02
  track_from: 0.25em               # extra letter spacing a tracked word starts with
  hold_shrink: 0.06                # after landing, type keeps shrinking by this fraction per second
  wipe_angle_deg: 12               # the wipe's leading edge leans this far from vertical

camera:
  move: none                       # the frame stays put; type and cards move instead
  roll_at_rest_deg: 0

presenter:
  pip:
    size: 0.28                     # square, fraction of frame height
    inset: 0.05                    # from the bottom and right edges, fraction of frame height
    corner: bottom_right

legibility:
  min_text: 0.018                  # labels inside UI cards

sound:
  reel:
    voiceover: none
    music: "bright, driving electronic track, steady to the end, then out with the logo"
  demo:
    voiceover: presenter
  event:
    voiceover: stage
    music: "uplifting electronic build"
  sfx: none

layout:
  anchor: center
  title_inset: 0.05                # demo titles sit top-left, this fraction of frame width in
  logo_width: 0.21                 # logo end card, fraction of frame width

formats:
  reel:
    aspect: "16:9"
    size: [1920, 1080]
    fps: 30
    duration_s: [60, 110]
    palette: [night, ink, violet, orchid, peach, coral, pink, purple, periwinkle, lilac, blush, glow-peach, glow-magenta]
    shot_s: [1.2, 2.7]
    cuts: on_beat
    tempo_bpm: 129
    loudness_lufs: -14
  demo:
    aspect: "16:9"
    size: [1920, 1080]
    fps: 30
    duration_s: [45, 125]
    palette: [title-night, gold, lavender]
    cuts: free
  event:
    aspect: "16:9"
    size: [1920, 1080]
    fps: 24
    duration_s: 30
    palette: [slide-night, ink, new, ribbon-blue, lilac, ribbon-pink, ribbon-orange]
    shot_s: [0.5, 1.5]
    cuts: on_beat
    tempo_bpm: 108
    loudness_lufs: -15.5
---

# Stripe: VIDEO.md

> Not affiliated with or endorsed by Stripe. Stripe's name, logo and fonts belong to Stripe.

Values in `code` refer to the tokens above.

## 1. Atmosphere

Confident, bright and very polished. A Stripe reel is a sentence told in pieces: a few words land on deep aubergine, the important ones lit up in a violet-to-pink gradient, and on the beat it cuts to the product doing exactly that. Cards are clean and frosted, the pointer clicks a toggle, a chart rises, and it cuts again. Between ideas a word fills a full-bleed gradient card in sunset or periwinkle. Nothing ever sits perfectly still: after each word lands, the whole line keeps easing slowly smaller until the cut. The colour is the brand: warm glows blooming from the top of the frame, gradients in the type, never a flat grey.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.night` | #211935 | Reel background |
| `color.ink` | #ffffff | Type, UI text |
| `gradient.text` | #a341d0 → #e166c5 | Key words in a phrase |
| `gradient.text-warm` | #ffffff → #fec2aa | Display words |
| `gradient.card-sunset` | #f35a6e → #db5aa6 → #ac51cf | Full-bleed cards, UI backdrops |
| `gradient.card-periwinkle` | #7f74ff → #bc9cff → #fac4ff | Full-bleed cards |
| `gradient.glow` | #ec999b → #c26fc2 → #211935 | Light blooming from the top edge |
| `color.title-night` / `color.gold` / `color.lavender` | #1d013a / #f5d162 / #decfdc | Demo title cards |
| `color.slide-night` / `color.new` | #10002c / #fccc3f | Event slides, "New" pill |
| `gradient.ribbons` | #1136f2 → #bc9cff → #f96595 → #fc8432 | Event backgrounds |

- Gradients run left to right in type and diagonally on cards.
- Only one or two words in a phrase take `gradient.text`; the rest stay `color.ink`.
- The glow sits behind the top of the frame and fades into `color.night` by about a third of the way down.
- UI draws from the same palette: buttons and toggles in coral, periwinkle or `gradient.text`, text in `color.night` (secondary text at 60%), on frosted white cards (`card`). The only other colours are real flags and third-party logos inside the product.

## 3. Typography in Motion

- **Phrases** use `type.statement`, centred, one idea per shot: "Automatically", then "convert prices to", then "local currencies". Each phrase holds for `time.phrase`, then cuts on the beat.
- **Words arrive one at a time**, `time.word_gap` apart. Each rises `motion.word_rise` from below and fades in over `time.word_in` on `ease.word`. As each new word joins, the line slides to stay centred (`time.recentre`, `ease.shift`).
- **After landing, type keeps moving.** The whole line shrinks by `motion.hold_shrink` per second, linearly, until the cut.
- **A single word can track in**: it starts with `motion.track_from` extra letter spacing and tightens over `time.track_in` on `ease.word`.
- **Display words** use `type.display` in upper case with `gradient.text-warm`, one or two words filling the frame.
- **Product names** use `type.product` in `gradient.text`, one per beat, at the end of a reel.
- **Inline pills**: a key word can sit inside a rounded outline pill with a gradient knob beside it, as if it were a toggle.
- **Demo titles** use `type.title` in `color.gold`, top-left, with `type.subtitle` in `color.lavender` bottom-left.

## 4. Motion & Easing

| Use | Curve | Duration |
|---|---|---|
| Words, cards and letters arriving | `ease.word` | `time.word_in`, `time.card_in`, `time.track_in` |
| The line re-centring | `ease.shift` | `time.recentre` |
| Title cards sweeping in or out | `ease.wipe` | `time.wipe` |
| Type shrinking during a hold | linear | the rest of the shot |

Arrivals are fast at the start and land very softly. Cuts do the big changes; motion within a shot is small and continuous.

## 5. Camera & Depth

- **No camera.** The frame doesn't move (`camera.move`). Type and cards move instead.
- **Flat, with depth from light.** Cards are frosted and slightly raised (`card.shadow`), over gradients. The glow gives the background depth.
- **Split screens.** Two versions side by side, each half on its own gradient, with small square labels at the top of the seam.
- **Event slides** are isometric: glassy tiles at 30°, stacking and filling in, in a deep violet panel.

## 6. Scenes

**A. Logo open**
The wordmark in a white box, centred, revealed as a gradient ribbon sweeps past behind it.

**B. Kinetic phrase**
One `type.statement` phrase on `color.night`, words rising in one by one (`time.word_in`), key words in `gradient.text`, the line re-centring as it grows and shrinking slowly once it lands. Cut on the beat to the next phrase.

**C. Gradient card**
A single word in `type.display` or `type.statement` on a full-bleed `gradient.card-sunset` or `gradient.card-periwinkle`, often tracking in (`time.track_in`).

**D. Product moment**
Frosted UI cards rise into place, staggered by `time.card_stagger`. The pointer moves to a toggle, button or menu, clicks, and the UI responds. Two variants side by side make a split screen.

**E. Data**
A chart or a grid of flag-and-amount pills fills in on `color.night`, with `gradient.glow` behind it.

**F. Roll call**
Product names in `type.product`, one per beat, centred, with `gradient.text`.

**G. Logo close**
Cut to the wordmark in a white box at `layout.logo_width`, centred. Hold, then out.

**H. Demo title card**
`type.title` in `color.gold`, top-left, on `color.title-night`, with "Sessions demo" in `type.subtitle` bottom-left. At the end of the demo the card sweeps back in from the left with a leading edge leaning `motion.wipe_angle_deg`, over `time.wipe` on `ease.wipe`.

**I. Demo screen**
A screen recording, full frame, with the presenter in the corner window (`presenter.pip`).

**J. Event slide**
A deep violet panel with a "New" pill in `color.new` top-left, the product name in two tones below it, and the product UI or isometric tiles on the right.

**K. Event teaser**
Fast cuts of the venue, stage and crowd on the beat (`formats.event.shot_s`), then `gradient.ribbons` sweeping across the full frame with the event line top-left and the date, link and times stacked bottom-right. It ends on the wordmark alone, then the event wordmark.

## 7. Do's and Don'ts

**Do**
- Tell one idea per shot, in a few words, and cut on the beat.
- Light up only the key words with a gradient.
- Bring words in one at a time from below, and keep the line centred as it grows.
- Keep type moving slowly after it lands.
- Show the real UI doing the thing the words just said.

**Don't**
- Put more than one short phrase on screen.
- Fill every word with a gradient, or use flat grey type.
- Move the camera.
- Use a dark UI on a dark background; product cards are light and frosted.
- Let type sit completely still during a hold.
- Bring in colours outside the palette, such as a green "success" state or a separate grey.
- Use Stripe's logo, wordmark, gradients artwork or product UI.

## 8. Formats & Aspect Ratios

**Reel** (`formats.reel`): 16:9 at 30fps, one to two minutes, no voice. A, then alternate B with C, D and E, finishing with F and G.

**Demo** (`formats.demo`): 16:9 at 30fps. H, then I for the length of the demo, then H again.

**Event** (`formats.event`): 16:9 at 24fps, 30 seconds. Venue and stage shots cut on the beat, J for each announcement, then K.

**Sound** (`sound`)
- Reel: a bright, driving electronic track at about `formats.reel.tempo_bpm`, loud (`formats.reel.loudness_lufs`), steady to the end and out with the logo. Cuts land on the beat.
- Demo: the presenter's voice from the stage.
- Event: stage sound and an uplifting electronic build at about `formats.event.tempo_bpm`.
- No sound effects (`sound.sfx`).

**Aspect ratios**
All formats are 16:9.

## 9. Agent Prompt Guide

**Quick reference**
- Background `#211935`, type `#ffffff`, key words in a `#a341d0` → `#e166c5` gradient
- Full-bleed cards in `#f35a6e` → `#db5aa6` → `#ac51cf` or `#7f74ff` → `#bc9cff` → `#fac4ff`
- Söhne (or Inter) semibold, sentence case, about 13% of frame height
- Words rise in one at a time, 340ms apart, over 600ms on `cubic-bezier(0.25, 0.9, 0, 1)`; the line re-centres over 340ms
- Once landed, type shrinks 6% per second until the cut
- One phrase per shot, about 1.2–1.6s, cut on the beat at 129 bpm
- Frosted white UI cards, a real pointer clicking, no camera moves

**Prompt**

> Read VIDEO.md and make a [reel | demo | event] video for [product], following `formats.[reel | demo | event]`. The story as short phrases: [3–6 phrases, key words marked]. The product moment after each phrase: [the UI to show]. Product names for the roll call: [names].
