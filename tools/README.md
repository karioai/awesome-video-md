# Measuring a VIDEO.md

How to get the numbers for a VIDEO.md from reference videos: download them, then measure cuts and curves with `measure.py`.

> **Never commit footage.** Reference videos are for private analysis only. Keep them in `refs/`, which is git-ignored. Only the numbers go into VIDEO.md.

## 1. Get the reference videos

Pick videos that are mostly motion graphics (not a talking presenter), in the highest frame rate available. **60fps sources give curves twice as accurate as 30fps.**

| Brand | Videos measured | Notes |
|---|---|---|
| **Linear** | *Introducing Linear Releases* (2026, 60fps) · *Linear Asks* (30fps) | Avoid walkthroughs with a presenter on screen, like *The next generation of Linear Projects*: there's no motion design to measure. |

For a new brand, pick 2–3 videos the same way: produced motion pieces, not stage or screen recordings.

Add the exact URLs you used to the `references:` list in each VIDEO.md.

To save a copy for analysis (check the platform's terms first; screen-recording at 60fps also works):

```bash
pip install yt-dlp
mkdir -p refs/linear
yt-dlp -f "bv*[height<=1080][fps>=50]+ba/bv*[height<=1080]+ba" --merge-output-format mp4 \
  -o "refs/linear/%(title)s.%(ext)s" "<video URL>"
```

## 2. Install

```bash
pip install numpy scipy opencv-python matplotlib   # plus ffmpeg on your PATH
```

## 3. Measure the rhythm

```bash
python3 tools/measure.py cuts "refs/linear/Introducing Linear Releases.mp4"
```

Gives cuts per minute, average and median shot length → `pacing.avg_shot`. Skim `cut_times_s` and drop anything that's a flash or wipe rather than a real cut.

## 4. Measure a curve

1. Find a clean move: one headline rising in, a card sliding, a fade. Plain background is best.
2. Export gridded frames around it to read the coordinates:

   ```bash
   python3 tools/measure.py frames video.mp4 --start 12 --end 14 --every 4 --out frames
   ```

3. Track it. The ROI is a box (`x,y,w,h` in pixels) that holds the element for the **whole** move and nothing else that moves:

   ```bash
   python3 tools/measure.py track video.mp4 --start 12.2 --end 13.6 \
     --roi 560,420,800,240 --prop y --plot linear-headline.png
   ```

   | `--prop` | Use for |
   |---|---|
   | `y` / `x` | rises, drops, slides |
   | `scale` | zooms, pops, cards growing |
   | `opacity` | fades and blur-ins (add `--bg-time` = a moment when the ROI is empty) |

4. Read the result:

   ```json
   "duration_ms": 722,
   "cubic_bezier": "cubic-bezier(0.168, 0.939, 0.307, 1.0)",
   "curve_family": "settle",
   "nearest_presets": [{"name": "expo-out", ...}]
   ```

   Open the plot and check the purple fit runs through the dots.

## 5. How accurate is it?

Tested on synthetic videos with known curves, compressed like web video:

| Truth | Measured |
|---|---|
| expo-out, 800ms, 80px rise | `cubic-bezier(0.168, 0.939, 0.307, 1.0)`, 722ms |
| quint-out fade, 600ms | `cubic-bezier(0.227, 0.864, 0.325, 1.0)`, 551ms |
| expo-in-out slide, 600ms | `cubic-bezier(0.872, -0.002, 0.131, 1.0)`, 601ms |
| quint-in exit, 300ms | `cubic-bezier(0.639, 0.0, 0.781, 0.0)`, 300ms |

- **Shape and start time are reliable.**
- **Ease-out durations read about 10% short**, because the last few percent of the move is smaller than a pixel. Round up to the nearest 50ms (722 → 750–800).
- A `warning_fit` means the move is probably a spring or has two stages. Note it as a spring in the VIDEO.md rather than forcing a bezier.

## 6. Helper scripts

`measure.py` covers cuts, fades and single moves. Some motion needs its own approach; these live in `tools/extras/`:

| Script | Measures | Example |
|---|---|---|
| `type_on.py` | Typewriter titles: time of each character, cursor | `python3 tools/extras/type_on.py video.mp4 21.6 26.6` |
| `camera_motion.py` | Camera zoom, pan and roll across a shot, from tracked features | `python3 tools/extras/camera_motion.py video.mp4 11.0 15.4 cam.npy` |
| `fit_cut_move.py` | The easing of a camera move that is cut before it ends | `python3 tools/extras/fit_cut_move.py cam.npy` |
| `cursor_track.py` | A large round cursor's path, and the easing of each move | `python3 tools/extras/cursor_track.py video.mp4 19 44 path.npy` |
| `fit_spring.py` | Stiffness and damping of a move that overshoots | `python3 tools/extras/fit_spring.py video.mp4 1.9 3.2 330,380,1260,200 y 30 0.0` |

## 7. Record it

Measure at least **5 headline enters, 2 camera moves, 2 transitions and the cut rhythm of 2 videos** per brand. Put the medians in the tokens, and put your raw results in a `MEASUREMENTS.md` next to the VIDEO.md:

```
| Video | Time | Element | prop | ms | cubic-bezier | nearest |
|---|---|---|---|---|---|---|
| Introducing Linear Releases | 0:12.2 | headline | y | 722 | (0.168, 0.939, 0.307, 1) | expo-out |
```
