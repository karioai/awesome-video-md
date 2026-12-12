---
name: Hermès
spec: video.md/0.2
summary: Short live-action pieces built on one quiet, slightly surreal idea, such as boots walking through a forest on their own or a line traced across snow. Real places, natural light and a muted grade. Objects are shown in use, never on a plinth. There are no words until the end, when a small title phrase appears in the empty part of a held wide shot. Music only, no voice.

color:
  ink-light: "#ffffff"             # title over a dark or mid-tone shot
  ink-dark: "#000000"              # title over a pale shot (a white wall, snow)
  black: "#000000"                 # end fade, and the ground under the wordmark when it appears
  # Measured grades, five largest k-means clusters per video, largest first:
  grade-forest: ["#09120d", "#1d2820", "#3b4436", "#64694f", "#9f966e"]   # winter boots in a mossy forest
  grade-snow: ["#bbc6c8", "#d4dddb", "#9caab1", "#1a191e", "#6d777c"]     # lines traced in snow
  grade-wall: ["#aeb0ae", "#d7d9d7", "#818381", "#505250", "#0f110f"]     # black and white, a line drawn along a wall
  grade-sea: ["#090b0b", "#6f7a76", "#9ba298", "#344647", "#c0c5bb"]      # silk, a ring and the open sea
  grade-terracotta: ["#56412f", "#261f12", "#826b59", "#a79a8b", "#bbc7c6"] # a rider's bag against a clay wall
  grade-table: ["#090a05", "#362615", "#5a462e", "#77694e", "#a09277"]    # tableware on a dark wooden desk

grade:
  saturation: [0.0, 0.36]          # mean HSV saturation per video; one is black and white
  luminance: [39, 178]             # mean luma per video, 0 to 255; each video keeps one key
  orange_share: [0.0, 0.29]        # share of pixels in the orange hue band; high only where the product is orange or tan leather
  black_share: [0.03, 0.52]        # share of near-black pixels; the night and interior pieces sit mostly in shadow

type:
  title:
    family: varies                 # a new face for each campaign: geometric sans, bold grotesque, a soft slab serif, a monospace
    substitute: ["Jost", "Inter", "Roboto Slab", "IBM Plex Mono"]
    weight: [400, 700]
    case: [sentence, lower, small-caps]
    line_height: [0.035, 0.047]    # fraction of frame height, ascender to descender
    width: [0.09, 0.23]            # fraction of frame width
    tracking: [0, 0.12]            # em; widest on the monospace and small-caps titles
    color: [ink-light, ink-dark]   # by what is behind it
    lines: [1, 2]
  wordmark:
    height: 0.10                   # the house mark with its carriage and "Paris", fraction of frame height (one measured case)
    width: 0.10                    # fraction of frame width

title:                             # the one line of text in most videos
  position: [center, right-of-center]   # 3 of 6 centred; 3 sit right of centre, x 0.65 to 0.77 of frame width
  center_y: [0.43, 0.80]
  enters: cut                      # appears within 1 or 2 frames, or fades in under 200ms; no movement
  hold_s: [1.6, 3.0]
  from_end_s: [0, 4.5]             # usually holds to the last frame; once it is followed by a final reveal
  count: [0, 2]                    # a second line can appear earlier, set the same way (a colour named over the product)

time:
  duration_s: [10, 55]
  shot_s: [0.7, 3.4]               # median shot length per video
  shots: [10, 62]

camera:
  still_share: [0.12, 0.68]        # locked-off
  slow_share: [0.18, 0.67]         # drifts, tracks, slow pushes
  fast_share: [0.10, 0.61]         # whip pans, handheld follows, things flying past the lens
  lens: [wide, macro]              # wide landscapes against tight details of hands, leather, stitching, a clasp

ending:
  hold: wide                       # a held wide shot with room for the title
  fade_to_black: true              # 2 of 8 fade to black after the last shot
  wordmark: rare                   # the mark on black in 1 of 8; once printed on the object itself

sound:
  voiceover: none                  # no speech or sung words in any of the 8 measured videos
  music: score                     # instrumental
  loudness_lufs: [-19.3, -12.7]

formats:
  campaign:
    aspect: "16:9"
    size: [1920, 1080]
    fps: 25
    duration_s: [10, 55]
---

# Hermès: VIDEO.md

> Not affiliated with or endorsed by Hermès. Hermès's name, wordmark, carriage mark and products belong to Hermès.

Values in `code` refer to the tokens above.

## 1. Atmosphere

Quiet, witty and unhurried. Each video takes one small idea and plays it straight: riding boots stroll through a mossy forest with no one in them; someone drags a scarf to draw loops across a snowfield; a line of ink runs along a white wall and turns out to lead somewhere. Everything is real and photographed in a real place, so the idea feels like a magic trick rather than an effect. Nothing is explained. The products are part of the scene, worn, carried or used, and the video never stops to present them.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.ink-light` | #ffffff | Title over dark and mid-tone shots |
| `color.ink-dark` | #000000 | Title over pale shots: a white wall, snow |
| `color.black` | #000000 | End fade; ground under the wordmark |
| `color.grade-*` | five swatches each | Measured grades of six videos |

- **There is no house palette on screen.** Each video gets the palette of its location: moss and bark (`color.grade-forest`), blue-white snow (`color.grade-snow`), slate sea (`color.grade-sea`), terracotta clay (`color.grade-terracotta`), lamp-lit wood (`color.grade-table`). One video is entirely black and white (`color.grade-wall`).
- **The grade is muted.** Mean saturation stays at or below `grade.saturation`'s top value. Each video keeps one key, low or high (`grade.luminance`).
- **Orange is not everywhere.** In most of the videos it covers under 3% of the frame (`grade.orange_share`). It only grows when the product is orange or tan leather, and then it belongs to the object: a box on concrete, a saddle bag against a clay wall.
- **Natural light.** Low sun, overcast sky, a desk lamp, a window. Night and interior pieces sit mostly in shadow (`grade.black_share` up to half the frame).

## 3. Typography in Motion

- **Most videos have no words until the end.** Then one short title phrase (`type.title`) appears in the empty part of the last wide shot: "winter spins a tale", "Ride on!", "Drawing on your mind", "tracing wonder".
- **It's small.** `type.title.line_height` is 3.5 to 4.7% of frame height, and the phrase spans `type.title.width` of the frame. It is never a headline.
- **It doesn't animate.** It cuts on or fades in quickly (`title.enters`), holds `title.hold_s`, and goes with the shot.
- **It sits where the picture is empty.** Centred over soft focus, or right of centre against a wall or the sea (`title.position`, `title.center_y`).
- **Each campaign chooses its own face** (`type.title.family`). Measured examples include a geometric sans in lower case, a bold grotesque in sentence case, a soft slab serif, widely spaced monospace, and two lines of tracked small caps. The colour is black or white, whichever reads against the shot.
- **A second line** can appear earlier in the video, set the same way and in the same place. For example, a colour is named in small caps beside the product (`title.count`).
- **The wordmark is rare** (`ending.wordmark`). It appears small and centred on black after the title in one video (`type.wordmark`) and as the opening frame of another. In a third it appears only printed on the product.

## 4. Motion & Easing

| Use | How | Duration |
|---|---|---|
| Shot to shot | straight cut | 1 frame |
| Title in | cut, or a fast fade | under 200ms |
| Title out | with the shot, or a fade to black | `title.hold_s` |
| Last shot | fade to black, in some | — |

- All movement comes from the camera and from what's in the shot: fabric in wind, a horse, hands at work, water. No graphics move on top of the picture.
- Pace depends on the idea. A forest walk holds still frames for over a second each (`camera.still_share` 68%). A riding piece is mostly whip pans and things flying past the lens (`camera.fast_share` 61%). Median shot length per video runs `time.shot_s`.

## 5. Camera & Depth

- **Wide, then very close.** Wide shots set the place, often with a small figure or object in a large landscape. Macro shots go in on stitching, a buckle, a ring catching the sun, a hand on leather (`camera.lens`).
- **The camera is often low.** Shots are taken at boot height in the forest, from snow level, or at table height looking down.
- **Hands do things.** They draw, pour, fasten or throw, and are framed tightly at the wrist.
- **Slow drifts and tracks** are the norm (`camera.slow_share`). Locked-off frames are used for the surreal beats, so the trick reads plainly.
- **The ending holds wide** (`ending.hold`), with room left for the title.

## 6. Scenes

**A. Cold open**
Straight into the place: a forest floor, the sea's surface, a snowfield seen from above. No title or logo, except in one video that opens on the wordmark.

**B. The idea, shown**
The surreal or playful beat, played straight. The boots walk; the scarf draws; the shell is held to a rider's ear. Locked-off or a slow track, so the idea is clear.

**C. Detail run**
Two to five fast close-ups of material and making: leather, silk, porcelain, a clasp, a hand.

**D. Wide breath**
A landscape with the figure or object small in it, held a beat longer than the shots around it.

**E. Return**
The idea once more, bigger or completed: the loops in the snow seen from above, the line reaching the wall's corner.

**F. Title**
The held wide shot, with the phrase small in its empty space (`title`), for `title.hold_s`. It usually holds to the last frame; once, one last reveal follows it (`title.from_end_s`): the person and the bag the line led to.

**G. End**
Cut out, or fade to black (`ending.fade_to_black`). The wordmark on black only occasionally.

## 7. Do's and Don'ts

**Do**
- Build the video on one simple, slightly impossible idea, filmed for real.
- Shoot real places in natural light, and let the location set the palette.
- Keep the grade muted.
- Show the objects being worn, carried and used.
- Cut wide against macro, and hold the surreal beats on a still frame.
- Keep text to one small phrase at the end, placed in empty space.
- Use instrumental music only.

**Don't**
- Explain the idea, add a voice, or caption the shots.
- Put graphics, frames, lower thirds or animated type over the picture.
- Make the title big, bold or moving.
- Paint everything orange; orange belongs to the object when it appears at all.
- Show products on a plinth or turning in a void.
- End on a logo sting or a call to action.
- Use Hermès's name, wordmark, carriage mark, patterns or products.

## 8. Formats & Aspect Ratios

**Campaign video** (`formats.campaign`): 16:9 at 25fps, 10 to 55s (`time.duration_s`), with `time.shots` shots. Opens cold (scene A), shows the idea (B), cuts details and wide shots around it (C, D), returns to the idea (E), and ends on the title in a held wide (F), then cut or fade (G).

**Sound** (`sound`)
- An instrumental score (`sound.music`). There is no voice and no sung words (`sound.voiceover`).
- Integrated loudness varies widely across the set (`sound.loudness_lufs`).

**Aspect ratios**
These references are 16:9. The title is sized by `type.title.line_height` against frame height and keeps to the empty part of the frame.

## 9. Agent Prompt Guide

**Quick reference**
- Live action only, in a real place with natural light, graded muted (saturation 0.36 or less)
- One playful idea, played straight and never explained
- Cut wide landscapes against macro details of hands and materials, with shots 0.7 to 3.4s long
- No text until the end: one small phrase, 3.5 to 4.7% of frame height, black or white, centred or right of centre in empty space
- The title cuts on with no animation and holds 1.6 to 3s
- Cut out or fade to black; the wordmark only rarely
- Instrumental music, no voice, −19 to −13 LUFS

**Prompt**

> Read VIDEO.md and make a campaign video for [house or product], following `formats.campaign`. The idea: [one simple, slightly impossible thing, filmed for real]. Location and light: [place, time of day]. Closing phrase: [three or four words]. Footage: [the shots you have].

---

Source videos: [Winter spins a tale](https://www.youtube.com/watch?v=pu_Jns_iUU0) (Dec 2026) · [Ride on!](https://www.youtube.com/watch?v=MKw6dC5ukIw) (Sep 2026) · [Hermès Natures Marines tableware collection](https://www.youtube.com/watch?v=EUSXCKfpBz0) (May 2026) · [Watches and Wonders Geneva 2026](https://www.youtube.com/watch?v=um1N1aya9WI) (Apr 2026) · [Saut Hermès 2026 at the Grand Palais](https://www.youtube.com/watch?v=t17DufzwFzw) (Mar 2026) · [Hermès, crossing horizons](https://www.youtube.com/watch?v=qX0Hm9-zuT8) (Feb 2026) · [Hermès Plein Air](https://www.youtube.com/watch?v=ugqNqqa0lVY) (Jan 2026) · [Tracing Wonder](https://www.youtube.com/watch?v=lho1IYxZv9Y) (Nov 2025) · [Hermès, drawing on your mind](https://www.youtube.com/watch?v=LwuU4VRQMuM) (Nov 2025) · [Red, only Red, nothing but Red | Rouge Hermès](https://www.youtube.com/watch?v=GCeCldAQSf4) (Oct 2025)
