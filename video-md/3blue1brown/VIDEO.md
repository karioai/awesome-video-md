---
name: 3Blue1Brown
spec: video.md/0.2
summary: Long-form maths explainers animated in code. Bright, colour-coded maths sits on pure black while the narrator talks the viewer through it. Equations are written on, terms slide into place between steps, and what isn't being discussed is dimmed rather than removed. Each animation runs about a second, then rests about a second while the narration catches up. There is no logo and no title card. The video opens straight on the problem and closes on a scrolling list of supporters.

color:
  ground: "#000000"                # most frames, in 6 of 6
  panel: "#181818"                 # grey ground behind recaps and screens-within-screens
  ink: "#ffffff"                   # text and maths at full strength
  dim: ["#434542", "#8c8e8b"]      # the same text faded back for context
  blue: "#0074a0"                  # deep blue fills; the most common flat colour, in 6 of 6
  cyan: ["#00acec", "#20c4f8"]     # bright blue highlights, in 6 of 6
  teal: "#14a08c"                  # the second set in a split, such as the right half of a code tree
  mint: "#1cd0b0"                  # teal for a key word
  yellow: "#fcfc00"                # emphasis and the answer
  gold: "#fcd820"                  # filled areas such as histogram bars
  red: "#fc6880"
  orange: "#fc6030"
  green: "#68bc40"
  magenta: "#fc70b8"
  violet: "#6c74e0"
  royal: "#406cfc"

type:
  text:
    family: "Computer Modern (LaTeX)"
    substitute: "CMU Serif"
    weight: 500
  math: latex                      # typeset equations, italic variables
  code:
    family: monospace              # binary strings and code
  header:
    cap_height: 0.040              # fraction of frame height, e.g. a "Key Properties" header
    top: 0.021
    underline: fade-ends           # a hairline under it, fading out at both ends
  chapter:
    cap_height: 0.082              # a chapter title alone on black
    width: 0.47                    # fraction of frame width
    position: centre

motion:
  animation_s: [1.0, 1.3]          # median length of a move, 2D-led videos (interquartile 0.6-1.9)
  hold_s: [0.7, 1.2]               # median rest between moves
  moving_share: [0.45, 0.70]       # share of frames that change, 2D-led videos; 0.86 in the 3D-led one
  curve: ease-in-out               # moves start and end at rest
  chapter_in_ms: 800               # letters of a chapter title fade in scattered, not left to right
  chapter_hold_ms: 1400
  word_in_ms: 400                  # a key phrase written in one word at a time
  cuts_per_8min: [1, 10]           # hard cuts, in 4 of 6; the other two cut often between photos and 3D

time:                              # seconds
  length: [1385, 2692]             # 23 to 45 minutes
  credits: [20, 30]                # scrolling supporter list at the end, in 6 of 6
  narration_starts: 0              # the first word is on the first frame (3 of 3 checked)

sound:
  voiceover: narrator              # one calm, conversational narrator
  words_per_minute: [184, 204]
  gaps_db_below_speech: [13, 23]   # level of the pauses between words, below the speech
  loudness_lufs: [-18.7, -16.8]

formats:
  landscape:
    aspect: "16:9"
    size: [3840, 2160]
    fps: 30
---

# 3Blue1Brown: VIDEO.md

> Not affiliated with or endorsed by 3Blue1Brown. The channel's name, the pi creature characters and footage belong to their owners. The animation engine used for these videos, manim, is open source.

Values in `code` refer to the tokens above. These notes cover the channel's own animated explainers. Lectures recorded in front of an audience, and guest videos, are not described here.

## 1. Atmosphere

Patient, curious and precise. The viewer is shown why something is true, not told that it is. A narrator thinks out loud over the animation, poses the question first, and builds the answer one step at a time. Each step appears on screen as it is said. The look is restrained: black, white text and a few colours that each mean one thing. Everything that moves is the maths itself.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.ground` | #000000 | Almost every frame |
| `color.panel` | #181818 | Grey ground for recaps and screens-within-screens |
| `color.ink` | #ffffff | Text and maths |
| `color.dim` | #434542 to #8c8e8b | Text that stays on screen for context, faded back |
| `color.blue` / `color.cyan` | #0074a0 / #00acec, #20c4f8 | Deep and bright blue |
| `color.teal` / `color.mint` | #14a08c / #1cd0b0 | Second colour of a pair; key words |
| `color.yellow` / `color.gold` | #fcfc00 / #fcd820 | Emphasis, answers, filled areas |
| `color.red`, `color.orange`, `color.green`, `color.magenta`, `color.violet`, `color.royal` | #fc6880, #fc6030, #68bc40, #fc70b8, #6c74e0, #406cfc | Further variables and series |

- **A colour is a meaning.** A variable keeps its colour everywhere it appears: in the equation, on the graph and in the words on screen.
- **Dim, don't delete.** Terms that aren't being discussed stay where they are at about a third to a half of full brightness, so the viewer can see where the step came from.
- **Flat colour, thin lines.** Fills are flat, outlines are hairlines, and graph lines are thin. Glow and gradients appear only in 3D surfaces and shaded spheres.
- **Boxes for attention.** A thin rectangle in the term's colour is drawn round a term to point at it, rather than adding an arrow or a label.

## 3. Typography in Motion

- **One family** (`type.text`): LaTeX's Computer Modern for words and maths alike, so a sentence and an equation sit together. Variables are italic, as typeset.
- **Headers** (`type.header`): small, centred at the top, with a hairline under them that fades out at both ends.
- **Chapter titles** (`type.chapter`): alone on black, centred. The letters fade in in a scattered order (`motion.chapter_in_ms`) and hold (`motion.chapter_hold_ms`). Then they either fade or turn into the next idea; in one video, the letters scramble into binary digits.
- **Key phrases** are written in one word at a time (`motion.word_in_ms`), each word in its colour.
- **Equations change rather than replace.** Matching terms slide from one line to the next, and new terms fade in where they are needed.
- **Monospace** (`type.code`) is used only for binary and code.

## 4. Motion & Easing

| Use | Curve | Duration |
|---|---|---|
| Most moves: write, transform, slide | ease in and out | `motion.animation_s` |
| Rest between moves | hold | `motion.hold_s` |
| Chapter title in | scattered letter fade | `motion.chapter_in_ms` |
| Key phrase | word by word | `motion.word_in_ms` per word |
| 3D | slow continuous camera orbit | for the whole shot |

- **One idea, one move.** A move is about a second long and starts and ends at rest. The next move waits until the narration reaches it.
- **Continuity over cuts.** Hard cuts are rare (`motion.cuts_per_8min`). Scenes change by objects leaving, fading or turning into the next thing.
- **In 3D, the camera keeps drifting**, so 3D-led videos are moving most of the time (`motion.moving_share`).

## 5. Camera & Depth

- **2D** is a flat, locked frame. The camera pans or zooms only to follow the maths: into a graph, along a number line.
- **3D** objects (spheres, surfaces, vector fields) sit on a faint grid and turn slowly under a moving camera. Surfaces are shaded and partly transparent, with meshes drawn over them.
- **Screens-within-screens**: earlier scenes are shrunk into framed thumbnails on `color.panel` for recaps and "next chapter" previews.

## 6. Scenes

**A. The question**
The video opens on the problem itself, with no logo or title (`time.narration_starts`).

**B. Build**
A graph, diagram or equation is built step by step. Each phrase of narration gets one move, and terms are colour-coded and boxed as they are discussed.

**C. Derivation**
Lines of algebra transform into one another while earlier lines dim.

**D. Chapter title**
A centred title alone on black, faded in letter by letter.

**E. Recap**
Thumbnails of earlier scenes on the grey panel, with a key phrase written in word by word.

**F. Credits**
"Special Thanks to these channel supporters": names scroll in columns for the last 20 to 30 seconds, with a link to the support page at top right (`time.credits`; 6 of 6).

## 7. Do's and Don'ts

**Do**
- Open on the question, not a title.
- Give each variable one colour and keep it everywhere.
- Let one move happen per phrase, then rest.
- Dim what's done and keep it on screen.
- Change equations by moving matching terms.

**Don't**
- Add logos, title cards or decorative motion.
- Use more colours than there are things to tell apart.
- Remove context the viewer still needs.
- Cut between scenes when one object can turn into the next.
- Use the channel's pi creature characters.

## 8. Formats & Aspect Ratios

**Landscape** (`formats.landscape`): 16:9 at 30 fps (the newest is published up to 4K), 23 to 45 minutes (`time.length`). A typical run: the question (A), then several build and derivation stretches (B, C) separated by chapter titles (D), a recap (E), and the credits (F).

**Sound** (`sound`)
- One narrator speaking conversationally at 184 to 204 words a minute.
- The pauses between words sit 13 to 23 dB below the speech. Two of the six credit a composer for the music in their closing titles.
- `sound.loudness_lufs`: −18.7 to −16.8 LUFS.

**Aspect ratios**
These references are 16:9. Equations sit across the centre third of the frame, headers in the top 5%, and graphs fill the rest.

## 9. Agent Prompt Guide

**Quick reference**
- Pure black `#000000`, white Computer Modern text and LaTeX maths
- A few flat colours, each one tied to one variable or idea
- One ~1 s eased move per phrase, then a ~1 s rest
- Equations transform term by term; finished work dims, it doesn't vanish
- Chapter titles fade in letter by letter; no logo, no title card

**Prompt**

> Read VIDEO.md and make a maths explainer about [idea], following `formats.landscape`. Question to open on: [question]. Steps: [each step and what moves on screen]. Colours: [each variable and its colour from `color`]. Chapter titles: [titles].

---

Source videos: [This algorithm changed how I think about compression](https://www.youtube.com/watch?v=qbsb9DpdZ6s) (Nov 2026) · [Cross-entropy: Compression ratios as loss functions](https://www.youtube.com/watch?v=GlYgs6v2YfU) (Jul 2026) · [How to invent entropy](https://www.youtube.com/watch?v=l6DKRf-fAAM) (Jun 2026) · [How (and why) to take a logarithm of an image](https://www.youtube.com/watch?v=ldxFjLJ3rVY) (Mar 2026) · [Why you can't comb a hairy ball, and why we care](https://www.youtube.com/watch?v=BHdbsHFs2P0) (Jan 2026) · [Why Laplace transforms are so useful](https://www.youtube.com/watch?v=FE-hM1kRK4Y) (Nov 2025)
