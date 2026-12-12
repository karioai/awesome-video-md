---
name: Robinhood
spec: video.md/0.2
summary: Neon lime, warm near-black and stone. Pure motion graphics cut hard on the beat. Letterforms are drawn from their bezier points, palette columns slide in, and a field of dashes falls into rings. A big serif line is pushed up by the next. Line-art coins and wireframe shapes, lime line charts on dark cards, and product names typed after the wordmark. It ends on a wall of every card, then zooms into the lime one.

color:
  lime: "#cbfd00"                  # Robin Neon; measured #c4f101 to #d2fb09 across videos
  ink: "#1b170d"                   # warm near-black ground, and ink on light grounds
  black: "#000000"                 # opening drawing and end wall
  deep: "#100804"                  # ground behind a dark product card (the card is ink)
  white: "#ffffff"
  stone: "#d3cec9"                 # warm grey ground for big serif lines
  paper: "#e7e5e3"                 # lighter ground for line art and UI
  gold: "#b49f69"                  # Gold tier: serif lines, line art, wordmark
  down: "#fc4b50"                  # falling candles and prices (2025 ads, measured #e34445 to #fc4b50)

type:
  serif:
    family: "Martina Plantijn"
    substitute: "Fraunces"
    weight: 400
    case: sentence
    line_height: [0.27, 0.39]      # ascender to descender, fraction of frame height
    pitch: 1.08                    # line spacing, times that line height
    width: [0.66, 0.72]            # fraction of frame width
    lines: [2, 3]
    color: [ink, gold]
  sans:
    family: "RH Phonic"
    substitute: "Inter"
    weight: 400
    case: sentence
    line_height: 0.088             # small centred phrases ("Your Money")
    color: [white, ink]
  label:
    inherits: sans
    line_height: 0.02              # swatch names, chart labels, card captions
  wordmark:
    width: 0.40                    # mark and name centred, fraction of frame width
    product_width: 0.53            # with a product name typed after it

dashes:                            # the generative beat
  count: [500, 600]                # short strokes on a grid
  length: 0.024                    # fraction of frame height
  flow: true                       # they turn together like iron filings in a field
  settle: rings                    # then fall into concentric ellipses (squashed about 0.55)
  rings_to_wire: true              # the rings become spinning wireframe tori

chart:
  line: lime                       # about 3px at 1080p, on an ink card on deep
  head: glow_dot                   # a lime dot with a soft glow rides the line's end
  up: lime
  down: down
  range_pill: lime                 # 1D 1W 1M YTD ALL, the selected one in a lime pill

time:                              # milliseconds unless noted
  bpm: 129                         # cuts fall on the beat (465 ms)
  shot_s: [0.5, 5.0]               # most shots one to eight beats
  flash_ms: [100, 250]             # bursts of single frames: objects, cards, the collage
  push_ms: 250                     # the next serif line slides in from below and pushes the first up
  drift: 0.08                      # big type and wordmarks keep slowly scaling up, about 8% per hold
  column_ms: 250                   # one palette column slides in from the right per half beat
  type_on_ms: 300                  # a product name types on after the wordmark
  rise_ms: 400                     # gold serif lines fade up from the ground, bottom line first
  rise_stagger_ms: 100

end:
  wall: true                       # every card at once, then zoom into one lime card
  sign_off: "Welcome to the new [brand]."   # small, centred on lime
  lockup: true                     # small wordmark on lime, then legal on black

sound:
  voiceover: none
  music: "one produced electronic track, about 129 bpm, every cut on a beat"
  loudness_lufs: -13.4

formats:
  brand:
    aspect: "16:9"
    size: [1920, 1080]
    fps: 60
    duration_s: 47
---

# Robinhood: VIDEO.md

> Not affiliated with or endorsed by Robinhood. Robinhood, its feather mark, RH Phonic and its other marks belong to Robinhood Markets, Inc. Martina Plantijn belongs to Klim Type Foundry.

This is the motion language of Robinhood's 2024 identity film: pure motion graphics, no people, no filmed footage. The 2025 ads place the same lime, black and charts over filmed scenes. Here, only their charts and UI are measured. Values in `code` refer to the tokens above.

## 1. Atmosphere

Confident and fast, and expensive rather than playful. Cuts land on every beat and each frame holds one idea: a letter being drawn, a colour, a word, a chart. Electric lime does the shouting. Warm near-black, stone and gold make it feel like private banking. Big serif lines read like an editorial headline. Everything else is thin line art and real product UI.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.lime` | #cbfd00 | Full-bleed brand cards, chart lines, selected pills |
| `color.ink` | #1b170d | Warm near-black ground; ink on lime, stone and paper |
| `color.black` | #000000 | Opening letter drawing; the end wall behind the cards |
| `color.deep` | #100804 | Ground behind a dark product card |
| `color.white` / `color.stone` / `color.paper` | #ffffff / #d3cec9 / #e7e5e3 | Light grounds |
| `color.gold` | #b49f69 | The premium tier: serif lines, line art, wordmark |
| `color.down` | #fc4b50 | Falling candles and prices in product UI |

- **Flat colour, full bleed.** Each shot is one solid ground, switched on the cut. There are no gradients on grounds, and no shadows, except the soft glow on a chart's head.
- **Lime is a whole frame or a single stroke.** It fills a card edge to edge, or it's the one line, dot or pill on a dark card.
- **Gold replaces lime** for the premium tier, on `color.ink`. A faint vertical gradient runs through the gold type.
- Line art is white on dark grounds and ink on light ones, one hairline weight.

## 3. Typography in Motion

- **Two families.** A warm serif (`type.serif`) for statements and a plain sans (`type.sans`) for everything else. Sentence case throughout.
- **Serif statements** are huge, two or three lines, centred and tight (`type.serif.line_height`, `pitch`, `width`). A line arrives alone. On the next beat, the second line slides in from below and pushes the first up (`time.push_ms`). Both keep drifting larger while they hold (`time.drift`).
- **Gold lines rise** out of the dark ground, bottom line first (`time.rise_ms`, `rise_stagger_ms`), fading and sharpening as they lift.
- **Small sans phrases** sit alone in the middle of a big ground: "Your", cut to "Your Money". Single words like "Trade / Invest / Earn" appear one at a time, spaced across the centre at label size.
- **Product names type on** after the wordmark (`time.type_on_ms`). The suffix is swapped on each cut: Retirement, Stocks & ETFs, Crypto, Gold.
- **Labels** (`type.label`): swatch names with hex codes, chart values, card captions.

## 4. Motion & Easing

| Use | How | Duration |
|---|---|---|
| Letterforms | Outlines draw on, with bezier anchors and handles popping at each point; the camera pans along them | about 2s |
| Palette | Colour columns slide in from the right, one per half beat, then the last one sweeps across the frame | `time.column_ms` |
| Serif push | The new line enters from below and pushes the stack up, with a hard ease-out | `time.push_ms` |
| Dash field | Dashes turn in a flow, then fly into concentric rings and shrink to dots | about 2.5s |
| Wire objects | Rings spin as wireframe tori; coins stack up in line art | 1–2s |
| Charts | The lime line draws left to right while its glowing head rides along and the balance counts up | 1–2s |
| Pills | The lime highlight snaps from range to range | about 200ms |
| End wall | Cut to a wall of every card; it eases back, drifts, then zooms into one lime card that becomes the next frame | about 2s |

Moves are short and decisive: a hard ease-out, then a slow drift. Anything held keeps scaling up gently (`time.drift`) instead of freezing. Transitions are hard cuts, except the end wall's zoom.

## 5. Camera & Depth

- **Flat and frontal.** Grounds are flat colour, and depth comes from line art: wireframe coins, tori, stacked rings, 3D outline shapes.
- **The camera pans** across big letterforms and **zooms** into one card of the end wall. Elsewhere it's still.
- **Product UI** is shown flat: a dark rounded card with a balance, a lime chart and range pills. A phone outline is sometimes drawn around it in hairline.
- **Object beats.** About 15% of the film is single still frames of photoreal objects (a glass, a chain, a gold card) flashed for a beat or less (`time.flash_ms`). The rest is graphics.

## 6. Scenes

**A. Construction**
On black, outline letterforms draw on with their anchor points and handles, while the camera pans across.

**B. Wordmark**
The wordmark is cut on white, then on lime (`type.wordmark`).

**C. Palette**
On lime, the brand colours slide in as columns with their names and hex codes. The last one sweeps across the frame.

**D. Words**
Small sans words appear one by one. Then comes a big serif statement, pushed up line by line.

**E. Field**
Dashes flow, then fall into rings. The rings become spinning wire tori, and line-art objects build up (coins, shapes).

**F. Product**
Lime and paper beats: a circle draws on with value labels, range pills snap, and a lime chart draws on a dark card while the balance counts.

**G. Lineup**
The wordmark plus product names typed on, cut on the beat, ending on the gold tier on ink.

**H. Premium**
A gold serif statement rises out of the ink ground.

**I. End**
The wall of every card, a zoom into the lime card, "Welcome to the new [brand]." small on lime, the wordmark, then legal on black (`end`).

## 7. Do's and Don'ts

**Do**
- Cut on the beat, with one flat ground per shot.
- Keep lime for whole frames or a single stroke.
- Set statements in the big serif, tight and centred, and push lines up.
- Draw everything else as hairline line art or real product UI.
- Keep held frames drifting slowly larger.
- Switch to gold on ink for anything premium.

**Don't**
- Use gradients on grounds, drop shadows, or soft blobs of colour.
- Set statements in the sans or in capitals.
- Crossfade between shots.
- Mix lime and gold inside one product shot.
- Use Robinhood's feather mark, its wordmark, or its fonts.

## 8. Formats & Aspect Ratios

**Brand video** (`formats.brand`): 16:9, about 47 seconds, built from construction (A), wordmark (B), palette (C), words (D), field (E), product beats (F), lineup (G), premium (H) and end (I). A 25 to 30 second cut keeps A, B, D, E or F, G, H and I.

**Sound** (`sound`)
- One produced electronic track, music only, every cut on a beat (`time.bpm`).

**Aspect ratios**
These references are 16:9. Serif statements are sized by line height against frame height. In 9:16, stack the serif one word per line and keep the same height ratio.

## 9. Agent Prompt Guide

**Quick reference**
- Flat full-bleed grounds: lime `#cbfd00`, ink `#1b170d`, stone `#d3cec9`, paper `#e7e5e3`, black; gold `#b49f69` for premium
- Hard cuts on every beat (about 129 bpm); held frames drift slowly larger
- Huge tight serif statements, the next line pushing the last one up; small sans for everything else
- Hairline line art: letterforms with bezier points, a dash field falling into rings, wire coins and tori
- Lime chart line drawing on a dark card, a glowing head, a counting balance, lime range pills
- Product names typed on after the wordmark; end on a wall of cards and zoom into lime

**Prompt**

> Read VIDEO.md and make a brand video for [product], following `formats.brand`. Wordmark: [name]. Palette names: [colours]. Serif statements: [one or two lines each]. Product beats: [chart, balance, pills, ring]. Product names to type on: [list]. Premium tier: [name, in gold]. Sign-off: "Welcome to the new [name]."

---

Source videos: [It's a new dawn at Robinhood.](https://www.youtube.com/watch?v=i7rPKY5FxNM) (Oct 2024) · [Trade all in one place. On Robinhood.](https://www.youtube.com/watch?v=8oEQSOXnyPc) (Aug 2025, charts and UI only)
