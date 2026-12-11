---
name: Vox
spec: video.md/0.2
summary: Ten-minute explainers told by a host or narrator over a fast edit of footage, archive and documents. The argument is carried by graphics on warm, grainy paper, animated on twos and otherwise dead still - serif charts, a black timeline that slides between dates, quotes and statements. Yellow is the only accent - on name tags, keyword captions, highlighter on documents and the rule beside each name lower third. A wordmark sting lands about a minute or two in, and every video ends on a long credits card.

color:
  paper: "#f0eae3"                 # warm paper ground for graphics, finely grained
  paper-grey: "#e5e5e5"            # a neutral grey paper, in 2 of 7
  ink: "#2e2a28"                   # serif text, chart lines and the timeline on paper
  ink-soft: "#807b77"              # the continuation of a statement; sources
  yellow: "#fbf201"                # name tags, keyword captions, lower-third rule
  highlight: "#fcfd00"             # highlighter on documents and headlines
  sting-fringe: "#d6eb3e"          # misregistered edge on the sting as it builds
  credits-panel: "#282828"         # the end card's credits column
  credits-name: "#b4c9d1"          # names in the credits
  credits-role: "#e0e0e0"          # roles in the credits; the end wordmark
  black: "#000000"                 # the end card beside the panel

type:
  serif:
    family: "Vox's serif"
    substitute: "Merriweather"
    weight: 700
    use: chart titles, statements, timeline years, lower-third names
  sans:
    family: "Vox's sans"
    substitute: "Inter"
    use: sources, lower-third roles, name tags (bold caps), keyword captions (bold caps)
  chart_title: 0.043               # glyph height of a chart title, fraction of frame height
  source: 0.031                    # glyph height of the source line under it
  statement: 0.08                  # glyph height of a statement line
  timeline_year: 0.068             # glyph height of a year under the timeline (old-style figures)
  lower_third_name: 0.067          # ascender to baseline
  lower_third_role: 0.026
  margin_left: 0.10                # chart titles and sources, fraction of frame width

motion:
  graphics_fps: 12                 # paper graphics change about 12 times a second (42-58% of frames hold)
  graphics_camera: still           # no drift or push on paper graphics; only the timeline slides
  timeline_slide: 0.098            # one slide between dates, fraction of frame width, sine in-out
  timeline_slide_ms: 1200
  tag_wipe_in_ms: 730              # a yellow name tag wipes in left to right, eased in-out (one traced)
  tag_wipe_out_ms: 500             # and wipes off the same way
  highlight_wipe_ms: [500, 870]    # a highlighter stroke across one line
  sting_build_ms: 300             # the sting builds from slices, starting a beat after the cut (one traced)
  name_type_ms: 830                # lower-third name types on a letter a step; role rises under it

time:                              # milliseconds
  sting_hold: [3000, 4000]         # wordmark over footage
  end_card: [14200, 20000]         # 5 of 7 run 20s

layout:
  timeline_y: [0.64, 0.70]         # the timeline's line, fraction of frame height
  timeline_stroke: 0.0028          # line weight, fraction of frame height
  lower_third_x: 0.128             # the yellow rule's left edge, fraction of frame width
  lower_third_rule: [0.0047, 0.11] # rule width (of frame width) and height (of frame height)
  lower_third_bottom: 0.82         # rule bottom, fraction of frame height
  bug_width: 0.086                 # the wordmark bug, top right, fraction of frame width
  bug_margin: [0.017, 0.028]       # right (of width) and top (of height)
  credits_panel_width: 0.36
  end_mark: [0.35, 0.30]           # end wordmark width (of frame width) and height (of frame height), centred at 0.71 across

sound:
  voiceover: host or narrator      # 7 of 7, with interview clips
  music: library bed under the voice
  loudness_lufs: [-26.5, -21.2]

formats:
  explainer:
    aspect: "16:9"
    size: [1920, 1080]
    fps: [23.976, 29.97]           # 4 and 3 of 7
    duration_s: [518, 632]
    shot_s: [2.3, 3.3]             # median per video
---

# Vox: VIDEO.md

> Not affiliated with or endorsed by Vox or Vox Media. The Vox name, wordmark, fonts and footage belong to their owners.

Values in `code` refer to the tokens above.

## 1. Atmosphere

Curious, argued and documentary. A Vox explainer feels like a smart friend walking you through a story with the evidence on the table: a host talking straight to camera, then a quick run of news footage, archive photos, scanned documents and charts that back up each sentence. The graphics are quiet and editorial, set on warm paper rather than on screens, and yellow is the one colour that points at things.

## 2. Colour & Light

| Token | Value | Role |
|---|---|---|
| `color.paper` / `color.paper-grey` | #f0eae3 / #e5e5e5 | Ground for every graphic, with a fine grain |
| `color.ink` / `color.ink-soft` | #2e2a28 / #807b77 | Text, lines and bars on paper; secondary text |
| `color.yellow` | #fbf201 | Name tags, keyword captions, the lower-third rule |
| `color.highlight` | #fcfd00 | Highlighter over text on documents and headlines |
| `color.credits-panel` / `color.credits-name` / `color.credits-role` | #282828 / #b4c9d1 / #e0e0e0 | The end credits |

- **Paper, not screens.** Charts, timelines, statements and cut-out documents sit on `color.paper` in 5 of 7 videos and on `color.paper-grey` in 2. The paper carries a faint grain, and photos placed on it look printed. Paper graphics fill 8 to 18% of each video's running time.
- **Charts are monochrome.** Ink-dark lines and grey bars, with one value picked out in a second colour (red, green or blue) when the story needs it.
- **Yellow is the only accent**, and it always points: a tag on a face, a caption on footage, a highlighter stroke on a sentence.
- Footage and archive keep their own colour; old photos and films stay black and white.

## 3. Typography in Motion

- **A serif voice.** Chart titles, statements, timeline years and lower-third names are a bold serif (`type.serif`); sources, roles, tags and captions are a sans (`type.sans`).
- **Chart header.** Title (`type.chart_title`) and source line (`type.source`) top left at `type.margin_left`.
- **Statement card.** One sentence on paper (`type.statement`): the key clause in `color.ink`, the rest continuing in `color.ink-soft`, with the source top left and sometimes a small arrow beside it.
- **Name tags.** Bold caps in black on a `color.yellow` box, set on a portrait or archive photo, wiping in left to right (`motion.tag_wipe_in_ms`) and off the same way (`motion.tag_wipe_out_ms`).
- **Keyword captions.** Bold yellow caps over footage for a phrase or a figure ("700 TO 4"), sometimes with a hand-drawn yellow arrow or circle pointing at a person.
- **Lower thirds.** The name types on a letter at a time in white serif (`type.lower_third_name`, `motion.name_type_ms`), a thin yellow rule grows down beside it, and the role (`type.lower_third_role`) rises in underneath (`layout.lower_third_*`).
- **Documents** are real scans or screenshots; the sentence that matters is swept with a highlighter (`color.highlight`, `motion.highlight_wipe_ms`).

## 4. Motion & Easing

| Use | Curve | Duration |
|---|---|---|
| Paper graphics | stepped, `motion.graphics_fps` | — |
| Timeline slide to next date | sine in-out | `motion.timeline_slide_ms` |
| Name tag | wipe, eased in-out | `motion.tag_wipe_in_ms` / `motion.tag_wipe_out_ms` |
| Highlighter | wipe left to right | `motion.highlight_wipe_ms` |
| Shot to shot | hard cut | 1 frame |

- **On twos.** Graphics on paper change about 12 times a second even in 30fps videos, so they read as hand-made rather than slick.
- **Still once built.** Between moves a paper graphic holds dead still: no slow push or drift (`motion.graphics_camera`). Movement comes from things arriving, not from the camera.
- **Cuts are quick**: median shots of 2.3 to 3.3 seconds across a ten-minute video.

## 5. Camera & Depth

- **The host** is framed mid-shot, centred, in a lived-in set (bookshelves, a map, the outlet's wordmark as a prop). Interviewees appear on webcam-style framing or on location.
- **Graphics are flat.** No 3D, no perspective; documents and photos are flat cut-outs on paper.
- **Footage** is news clips, archive film and stock, each news clip credited in a small grey chip at the top left.
- The outlet's wordmark sits as a small white bug at the top right of nearly every shot (`layout.bug_*`).

## 6. Scenes

**A. Host to camera**
The host explains in a mid-shot; the first appearance carries the lower third.

**B. Footage run**
A quick run of news clips, archive and stock under the voice, with keyword captions and yellow callouts where a name or number matters.

**C. Timeline**
A black line across the paper at `layout.timeline_y` (`layout.timeline_stroke`), square markers, years in large serif below (`type.timeline_year`). Portraits, documents and objects rise up out of the line onto their date, get a yellow name tag, then sink back below it. Between dates the whole timeline slides sideways (`motion.timeline_slide`). Seen in 4 of 7.

**D. Chart**
Title and source top left, then the data builds: bars grow, a line draws, dots fill, a percentage counts. One highlighted value carries the point.

**E. Statement or quote**
A single sentence, or a quote with the speaker's name and portrait, on paper.

**F. Document**
A scanned page or a news headline, with one line swept in highlighter.

**G. Sting**
The outlet's wordmark, large and white, centred over a footage shot for `time.sting_hold`, after the cold open (7 of 7). It never pops on: a beat after the cut it builds from horizontal slices over about 0.3 s (`motion.sting_build_ms`), with a `color.sting-fringe` copy offset to its left that fades over about 0.8 s. It stays until the shot cuts away; the bug is hidden while it is on screen.

**H. End card**
A dark credits column (`layout.credits_panel_width`) right-aligned with roles in serif and names in bold sans caps, a thin white rule with yellow dots at each end on its edge, and the wordmark large on `color.black` to the right (`layout.end_mark`), held `time.end_card`.

## 7. Do's and Don'ts

**Do**
- Back every claim with something on screen: a clip, a document, a chart, a date.
- Put graphics on grainy warm paper, in ink and grey.
- Use yellow only to point at something.
- Animate graphics on twos, then let them sit still.
- Credit sources on charts and news clips.

**Don't**
- Use gradients, glows, 3D or slick UI-style charts.
- Push in or drift on finished graphics.
- Add colour to charts beyond the one value that matters.
- Use the Vox wordmark, its typefaces or its footage.

## 8. Formats & Aspect Ratios

**Explainer** (`formats.explainer`): 16:9, 8.5 to 10.5 minutes, cut every 2 to 3 seconds. Cold open with host and footage, the sting (G), then sections alternating host (A), footage (B) and paper graphics (C to F), closing on the host and the end card (H). 7 of 7 videos.

**Sound** (`sound`)
- Always narrated: a host on camera (6 of 7) or a narrator with experts (1), plus interview clips.
- A quiet music bed sits under the voice throughout; the tracks are credited on the end card.
- Mixed for talk, not for impact: `sound.loudness_lufs`.

**Aspect ratios**
These references are 16:9. Keep chart headers top left, lower thirds bottom left and the bug top right.

## 9. Agent Prompt Guide

**Quick reference**
- Graphics on grainy `#f0eae3` paper, bold serif in `#2e2a28`, sources in a small sans
- Yellow `#fbf201` only to point: name tags, keyword captions, the lower-third rule, highlighter on documents
- Graphics move on twos, then hold still; the timeline slides between dates
- Fast cuts (2 to 3 s) of footage, archive and documents under a narrated argument
- End on a credits column and the wordmark on black

**Prompt**

> Read VIDEO.md and make an explainer on [topic], following `formats.explainer` (or a [length] cut-down). Narration: [script]. Evidence for each section: [footage, documents, data, dates]. Outlet name for the sting and end card: [name].

---

Source videos: [Vancouverism, explained](https://www.youtube.com/watch?v=tFHOzuW8Fio) (Dec 2026) · [The paradox of Latino ICE agents](https://www.youtube.com/watch?v=X9hUgEy__ZE) (Nov 2026) · [How US intervention is changing Venezuela](https://www.youtube.com/watch?v=OPInvKC5zRc) (Nov 2026) · [Creatine, debunked](https://www.youtube.com/watch?v=uK_1UiwTANw) (Nov 2026) · [Why are fewer Black Americans getting GLP-1s?](https://www.youtube.com/watch?v=B74hdg_zo3Q) (Nov 2026) · [Why the right can't stop talking about communism](https://www.youtube.com/watch?v=5s32duTy_ic) (Nov 2026) · [Elite universities are losing Black students](https://www.youtube.com/watch?v=KVYNwthBcgM) (Oct 2026)
