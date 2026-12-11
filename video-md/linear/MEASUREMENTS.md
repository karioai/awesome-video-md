# Linear: measurements

The raw numbers behind [VIDEO.md](VIDEO.md). Agents don't need this file; it's here so anyone can check a value against the film it came from.

**Films**
- *Introducing Linear Releases* (2026), 30s, 1920×960, 60fps: https://www.youtube.com/watch?v=6dIwFoQ0eVg
- *Linear Asks*, 1:59, 1920×1080, 30fps: https://www.youtube.com/watch?v=jZvZfBl3VOw

**Tools** (all in [`tools/`](../../tools/README.md)): `measure.py` for cuts, fades and single moves; `extras/type_on.py` for typing; `extras/camera_motion.py` and `extras/fit_cut_move.py` for camera moves; `extras/cursor_track.py` for the cursor; `extras/fit_spring.py` for springs. Positions are in film pixels.

| Film | Time | Element | Measured |
|---|---|---|---|
| Releases | 21.75–22.63s | "RELEASES" type-on | cursor-only 217ms, then 8 steps at 83–100ms (mean 95ms) |
| Releases | 24.00–25.30s | "AVAILABLE NOW" type-on | cursor-only 283ms, then 13 steps at 83–100ms (mean 85ms) |
| Releases | 23.0s | cursor position | text ends at x=1089, cursor 1135–1182 (47px): one empty cell (~50px) between text and cursor |
| Releases | 22.63–24.00s | hold, clear | 1.37s hold, cleared in 1 frame, cursor solid throughout |
| Releases | 25.30–26.50s | hold, black, logo | 0.9s hold, 300ms black, logo in 1 frame |
| Releases | 8.94s | title card in | hard cut (≈1 frame) |
| Releases | 9.94–11.13s | title card out | 1196ms, nearest linear |
| Releases | 0.1–4.55s | camera | pan −261px, zoom +2.6%, roll −2.0°, speed roughly constant |
| Releases | 4.75–8.95s | camera | pan −283px, zoom −1.8%, roll +1.4°, speed constant |
| Releases | 10.95–15.4s | camera | zoom −23.3%, roll +15.3°; fit `(0.293, 0.234, 0.129, 1)` ≈ ease, full move ~7.3s, 61% shown |
| Releases | 15.6–21.6s | camera | zoom −36.5%, pan (586, 387)px; long ease-out, ~17% shown |
| Releases | whole film | cuts | 6 shots / 30s (scene detection at 0.08, checked by eye) |
| Asks | 0.0–1.1s | first message | fade ≈650ms after a faint start; slight scale-up from ~88% (curve unreliable) |
| Asks | 2.34s | message stack shift | 52px; spring k 261, c 21.7 (ζ 0.67), 5.8% overshoot, settles 403ms |
| Asks | 31.29s | cursor enters | 482px, 888ms, `(0.234, 0.216, 0.01, 1)` ≈ cubic-out |
| Asks | 32.79s | cursor hop | 203px, 797ms, `(0.266, 0.992, 0, 1)` ≈ expo-out |
| Asks | 35.25s | cursor hop | 173px, 1129ms, `(0.221, 1, 0.37, 1)` ≈ quint-out |
| Asks | 41.80s | cursor travel | 960px, 672ms, `(0.753, 0, 0.541, 1)` ≈ ease-in-out |
| Asks | 115.95s | end card out | 2061ms, nearest linear |
| Asks | 103.8s | end card in | not usable (overlaps the previous scene's fade) |

## Reproduce

Convert the films to H.264 first (OpenCV can't read the AV1 that YouTube serves):

```bash
ffmpeg -i "Introducing Linear Releases.mp4" -an -c:v libx264 -crf 10 -preset veryfast releases.mp4
ffmpeg -i "Linear Asks.mp4" -an -c:v libx264 -crf 10 -preset veryfast asks.mp4
```

| Row | Command |
|---|---|
| Type-on | `python3 tools/extras/type_on.py releases.mp4 21.6 26.6` |
| Title card in / out | `python3 tools/measure.py track releases.mp4 --start 8.9 --end 9.6 --roi 560,440,800,80 --prop opacity --bg-time 8.95` · `... --start 9.6 --end 11.2 ... --bg-time 11.15` |
| Logo in | `python3 tools/measure.py track releases.mp4 --start 26.25 --end 28.0 --roi 700,430,520,100 --prop opacity --bg-time 26.3` |
| Camera drifts | `python3 tools/extras/camera_motion.py releases.mp4 0.1 4.55` · `... 4.75 8.95` · `... 15.6 21.6 cam4.npy` |
| Camera pull-backs | `python3 tools/extras/camera_motion.py releases.mp4 10.95 15.4 cam3.npy && python3 tools/extras/fit_cut_move.py cam3.npy` · `python3 tools/extras/fit_cut_move.py cam4.npy` |
| Cuts | `python3 tools/measure.py cuts releases.mp4 --threshold 0.08` (then checked by eye) |
| Stack spring | `python3 tools/extras/fit_spring.py asks.mp4 1.9 3.2 330,380,1260,200 y 30 0.0` |
| Cursor moves | `python3 tools/extras/cursor_track.py asks.mp4 31.2 32.5 path.npy single` · windows `32.6 33.5`, `35.0 36.2`, `41.5 43.2` |
| End card out | `python3 tools/measure.py track asks.mp4 --start 114.5 --end 118.5 --roi 640,490,640,90 --prop opacity --bg-time 118.45` |
