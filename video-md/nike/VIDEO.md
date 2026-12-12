---
name: Nike
spec: video.md/0.2
summary: Vertical social spots where the type does the joke. A deadpan narrator undersells an athlete, and a tight stack of heavy condensed capitals pops on - word by word as it is spoken, or all at once - with an asterisk landing last. The asterisk leads to a footnote card - a grey page where a serif paragraph writes itself with the narration beside a small cut-out scene. It ends on the stack again and a small lockup, usually white over live footage.

color:
  white: "#ffffff"                 # the stack over footage; the lockup
  black: "#000000"                 # the stack on a light ground; footnote text
  ground: "#f2f2f2"                # the footnote card
  ground-white: "#fdfdfd"          # a plain white card for the stack, in 1 of 7
  night: "#040404"                 # a black card for the stack, in 1 of 7
  accent: "#04e294"                # a campaign colour for the stack on black, in 1 of 7 (one per product)

type:
  stack:
    family: "Nike's condensed grotesk"
    substitute: "Oswald"
    weight: 700
    case: upper
    cap_height: 0.073              # fraction of frame height
    line_pitch: 0.077              # baseline to baseline: lines nearly touch
    max_width: 0.81                # widest line, fraction of frame width
    block_center_y: 0.50           # the block sits in the middle of the frame
    align: center
  footnote:
    family: "a condensed text serif"
    substitute: "EB Garamond"
    line_pitch: 0.0435             # fraction of frame height
    left: 0.111                    # text column, fraction of frame width; the asterisk hangs outside it at 0.074
    top: 0.14
    column: 0.74

motion:
  word_on: pop                     # each word appears whole, in one frame, with no fade, slide or scale
  word_sync: spoken                # when the line is spoken (4 of 7), each word appears with it, 0.05-0.16 s after it starts
  whole_stack: unspoken            # when it is not (3 of 7), the whole stack appears at once
  asterisk_after_ms: [580, 1040]   # the asterisk lands after the last word (spoken) or after the stack (unspoken)
  line_lock: true                  # lines are laid out finished and centred; words fill in from the left without reflowing
  footnote_on: word                # the footnote paragraph is written a word at a time with the narration

time:                              # milliseconds
  stack_hold: [900, 1500]          # after the asterisk, until the cut
  lockup_hold: [1000, 3000]        # the lockup over footage, to the end

layout:
  lockup_height: 0.11              # lockup (athlete mark over swoosh), fraction of frame height, centred
  diorama: [0.70, 0.90]            # the footnote card's cut-out scene, top and bottom as fractions of frame height
  diorama_width: 0.55              # fraction of frame width, left of centre

sound:
  voiceover: deadpan narrator      # 6 of 7; one is a podcast-style conversation
  bed: quiet                       # a low bed under the voice; between words the track sits at -47 to -26 dB
  loudness_lufs: [-24.2, -15.0]    # 5 of 7 at about -24

formats:
  social:
    aspect: "9:16"
    size: [1080, 1920]
    fps: 23.976
    duration_s: [15, 30]           # 4 at 15 s, 3 at 30 s
---

# Nike: VIDEO.md

> Not affiliated with or endorsed by Nike. Nike's name, Swoosh, athlete marks, fonts and footage belong to their owners.

Values in `code` refer to the tokens above.

## 1. Atmosphere

Dry and confident. The spots pretend there is nothing to see: a narrator describes an elite athlete as ordinary, in a flat voice, while the pictures show otherwise. The type carries the punchline. A big, blunt stack of capitals spells out the understatement as it is said, and a small asterisk admits the truth. Nothing about the graphics moves for show. Words appear, hold and cut.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.white` | #ffffff | The stack over footage; the lockup |
| `color.black` | #000000 | The stack and footnote text on a light ground |
| `color.ground` | #f2f2f2 | The footnote card |
| `color.ground-white` / `color.night` | #fdfdfd / #040404 | Plain cards for the stack, one each |
| `color.accent` | #04e294 | A product colour for the stack on black, in one spot |

- **Type is pure white over footage** and pure black on the light grounds. No shadows, outlines, boxes or gradients behind it.
- **The footage keeps its own grade.** Colour comes from the athlete, the set and the shoe, not from graphics.
- **One accent per product**, used only for the stack on a black card (1 of 7).

## 3. Typography in Motion

- **The stack** (`type.stack`): heavy condensed capitals, centred, two or three short lines set so tight they nearly touch (`type.stack.line_pitch`), the widest line about `type.stack.max_width` of the frame, the block in the middle of the frame. The same geometry appears over footage, on white and on grey.
- **Word by word, as spoken.** When the narrator says the line (4 of 7), each word pops on whole as it is said (`motion.word_on`, `motion.word_sync`). Lines are laid out finished and centred, so words fill each line from the left without anything reflowing (`motion.line_lock`). When the line is not spoken (3 of 7), the whole stack pops on at once (`motion.whole_stack`).
- **The asterisk lands last**, half a second to a second later (`motion.asterisk_after_ms`), then the stack holds `time.stack_hold` and cuts away with the shot.
- **The footnote** (`type.footnote`): a condensed text serif in black on `color.ground`, set top left with the asterisk hanging outside the column. It is written a word at a time with the narration (`motion.footnote_on`) and stays until the card cuts.

## 4. Motion & Easing

| Use | Curve | Duration |
|---|---|---|
| Stack words | none: pop on | 1 frame |
| Asterisk | none: pop on | 1 frame |
| Footnote words | none: pop on | 1 frame |
| Shot to shot | hard cut | 1 frame |

- **No animated type.** Every graphic appears in a single frame and leaves with the cut. The timing against the voice is the whole effect.
- **The camera does the moving**: handheld and dolly moves in the live action, a locked-off frame for the footnote card.

## 5. Camera & Depth

- **Live action** framed tight on the athlete, often a close-up of the face reacting to the narration, in naturalistic sets (a living room, a hotel room, a court).
- **The footnote card is flat**: a grey page with a small cut-out scene (`layout.diorama`) of the athlete in miniature (at a table on a rug, with a cat) that keeps moving as live footage, grounded by a soft shadow.
- **The lockup** sits small in the centre of the last frame (`layout.lockup_height`): white over live footage in 5 of 7, on the card itself in the 2 footnote spots.

## 6. Scenes

**A. Stack over footage**
The understatement pops on over a shot of the athlete, the asterisk lands, a beat, cut. It opens 2 of 7 spots; in the rest it comes near the end, just before the lockup.

**B. Footnote card**
`color.ground` page, asterisk and serif paragraph writing itself top left with the narration, the cut-out scene below. The narration tells the "ordinary" story in flat, factual sentences (2 of 7, both 30 s).

**C. Stack on a card**
The same stack on `color.ground`, `color.ground-white` or `color.night`, black or accent, building as the line is said again.

**D. Lockup**
The final shot of live action with the small white lockup centred, held `time.lockup_hold` to the end (5 of 7; the footnote spots end with it on their card).

## 7. Do's and Don'ts

**Do**
- Let the voice time the type: one word, one pop.
- Keep the stack tight, heavy, centred and short.
- Use the asterisk as the turn, and land it last.
- Keep the footnote card plain: grey page, serif text, one small cut-out scene.

**Don't**
- Animate the type in (no slides, fades, scales or kinetic tricks).
- Put boxes, shadows or outlines behind the stack.
- Give the lockup its own end card after the footage; it sits on the last shot or on the last card.
- Use Nike's Swoosh, athlete marks, fonts or the line "Nothing special to see here".

## 8. Formats & Aspect Ratios

**Social** (`formats.social`): 9:16 vertical, 15 or 30 seconds, 23.976 fps. 15-second spots: stack (A), a few shots of the athlete, lockup (D). Two of the 30-second spots tell a story on the footnote card (B) and end on the stack on a card (C).

**Sound** (`sound`)
- A deadpan narrator (6 of 7) undersells the athlete; when the narrator says the stack's line, the type follows the voice word for word.
- A quiet bed sits under the voice.
- `sound.loudness_lufs`: most sit around −24 LUFS.

**Aspect ratios**
These references are 9:16. The stack's block centre and the lockup sit at the frame's centre; the footnote text sits in the top 45% and the cut-out scene below it.

## 9. Agent Prompt Guide

**Quick reference**
- Heavy condensed caps, centred, 2–3 tight lines, cap height ~7% of frame height
- Each word pops on as it is spoken (or the whole stack at once); asterisk last; no animated type
- Footnote card: `#f2f2f2` page, serif paragraph written word by word, small cut-out scene with a soft shadow
- End on a small lockup, white over the last shot
- Deadpan narration, quiet bed

**Prompt**

> Read VIDEO.md and make a vertical social spot for [brand], following `formats.social`. Narration: [an understated line about the athlete, said at the start and again at the end; a short, flat footnote story]. Stack text: [the understated line, 2–3 short lines], with an asterisk. Cut-out for the footnote card: [subject]. Lockup: [mark and wordmark].

---

Source videos: [*Just Caitlin Clark wishing assembling furniture was as easy as dismantling defenses](https://www.youtube.com/shorts/Yl-2rEIClJU) (Oct 2026) · [*Just Caitlin Clark making it look easy](https://www.youtube.com/shorts/EOWPA049TFE) (Oct 2026) · [*Just Caitlin Clark packing light](https://www.youtube.com/shorts/v1pejEZZJ2g) (Sep 2026) · [*Just a hooper who likes her breakfast balanced](https://www.youtube.com/shorts/rPdnb7A0NTQ) (Sep 2026) · [*Just a normal day for Caitlin Clark](https://www.youtube.com/shorts/im_a9GsANvw) (Sep 2026) · [*Just the Caitlin 1 'Jinx.'](https://www.youtube.com/shorts/X04iAN_QhOY) (Oct 2026) · [*Just someone who's made a hobby out of shooting from long range](https://www.youtube.com/shorts/jKSXP86Gars) (Oct 2026)
