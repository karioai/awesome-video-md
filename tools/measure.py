#!/usr/bin/env python3
"""
measure.py: measure easing curves, durations and cut rhythm from a reference film.

Subcommands
-----------
  cuts   Find every cut; report average shot length and cuts per minute.
  track  Track one element (a headline, a card) through a move and fit a cubic-bezier.
  frames Export frames so you can pick the region and time range for `track`.

Examples
--------
  # 1. Shot rhythm for the whole film
  python3 measure.py cuts film.mp4

  # 2. Export a contact sheet around 12s-14s to find a headline's box
  python3 measure.py frames film.mp4 --start 12 --end 14 --every 4

  # 3. Track that headline rising in, then fit its easing
  python3 measure.py track film.mp4 --start 12.0 --end 13.5 --roi 560,420,800,240 --prop y

Props for `track`:
  y, x      vertical / horizontal position of the element (rise, slide)
  scale     size of the element (zoom, pop)
  opacity   how visible the element is (fade, un-blur)

Needs: ffmpeg, python3, numpy, scipy, opencv-python, matplotlib
  pip install numpy scipy opencv-python matplotlib
"""
import argparse
import json
import os
import subprocess
import sys

import cv2
import numpy as np
from scipy.optimize import least_squares

# Named curves to compare against (CSS cubic-bezier control points)
PRESETS = {
    "linear": (0.0, 0.0, 1.0, 1.0),
    "ease": (0.25, 0.1, 0.25, 1.0),
    "ease-out": (0.0, 0.0, 0.58, 1.0),
    "ease-in-out": (0.42, 0.0, 0.58, 1.0),
    "sine-out": (0.61, 1.0, 0.88, 1.0),
    "quad-out": (0.5, 1.0, 0.89, 1.0),
    "cubic-out": (0.33, 1.0, 0.68, 1.0),
    "quart-out": (0.25, 1.0, 0.5, 1.0),
    "quint-out": (0.22, 1.0, 0.36, 1.0),
    "expo-out": (0.16, 1.0, 0.3, 1.0),
    "circ-out": (0.0, 0.55, 0.45, 1.0),
    "sine-in-out": (0.37, 0.0, 0.63, 1.0),
    "cubic-in-out": (0.65, 0.0, 0.35, 1.0),
    "quart-in-out": (0.76, 0.0, 0.24, 1.0),
    "expo-in-out": (0.87, 0.0, 0.13, 1.0),
    "cubic-in": (0.32, 0.0, 0.67, 0.0),
    "quint-in": (0.64, 0.0, 0.78, 0.0),
}


# ---------------------------------------------------------------- bezier maths
def bezier(t, x1, y1, x2, y2):
    """Evaluate a CSS cubic-bezier at time t (0..1); returns progress."""
    t = np.asarray(t, dtype=float)
    lo, hi = np.zeros_like(t), np.ones_like(t)
    for _ in range(40):  # bisection on the x-curve, robust for any control points in [0,1]
        s = (lo + hi) / 2
        xs = 3 * (1 - s) ** 2 * s * x1 + 3 * (1 - s) * s ** 2 * x2 + s ** 3
        too_far = xs > t
        hi = np.where(too_far, s, hi)
        lo = np.where(too_far, lo, s)
    s = (lo + hi) / 2
    return 3 * (1 - s) ** 2 * s * y1 + 3 * (1 - s) * s ** 2 * y2 + s ** 3


def fit_bezier(t, p):
    def resid(c):
        return bezier(t, *c) - p

    best = None
    for start in [(0.25, 0.1, 0.25, 1.0), (0.16, 1.0, 0.3, 1.0), (0.65, 0.0, 0.35, 1.0), (0.4, 0.0, 1.0, 1.0)]:
        r = least_squares(resid, start, bounds=([0, -0.6, 0, -0.6], [1, 1.6, 1, 1.6]))
        if best is None or r.cost < best.cost:
            best = r
    c = best.x
    rmse = float(np.sqrt(np.mean(resid(c) ** 2)))
    return tuple(round(float(v), 3) for v in c), rmse


def nearest_presets(t, p, n=3):
    scores = []
    for name, c in PRESETS.items():
        scores.append((float(np.sqrt(np.mean((bezier(t, *c) - p) ** 2))), name))
    return sorted(scores)[:n]


def fit_move(times, p):
    """Fit p(t) = bezier((t - t0) / dur), with progress held at 0 before and 1 after the move.

    Three families are tried, because the end of an ease-out is nearly invisible and a fully free
    fit "cheats" by stopping short of 100%:
      settle  y2 = 1   ends at zero speed (ease-out, ease-in-out): most UI and type moves
      launch  y1 = 0   starts at zero speed, ends fast (ease-in): exits
      free    all four control points free (springs, overshoots, odd curves)
    The free fit is only chosen when it is clearly better.
    """
    i1 = int(np.argmax(p > 0.02))
    t_first = times[max(i1 - 1, 0)]
    t_99 = times[int(np.argmax(p > 0.99))] if (p > 0.99).any() else times[-1]
    span = max(t_99 - t_first, 1 / 30)

    def run(fixed):
        names = ["t0", "dur", "x1", "y1", "x2", "y2"]
        lo_all = dict(t0=times[0] - span, dur=1 / 120, x1=0, y1=-0.6, x2=0, y2=-0.6)
        hi_all = dict(t0=times[-1], dur=(times[-1] - times[0]) * 1.5, x1=1, y1=1.6, x2=1, y2=1.6)
        free = [n for n in names if n not in fixed]

        def full(v):
            d = dict(fixed)
            d.update(zip(free, v))
            return [d[n] for n in names]

        def resid(v):
            t0, dur, x1, y1, x2, y2 = full(v)
            u = np.clip((times - t0) / max(dur, 1e-3), 0, 1)
            return bezier(u, x1, y1, x2, y2) - p

        lo = [lo_all[n] for n in free]
        hi = [hi_all[n] for n in free]
        best = None
        for k in (1.0, 1.4, 2.0, 2.8):
            for cp in [(0.25, 0.1, 0.25, 1.0), (0.16, 1.0, 0.3, 1.0), (0.65, 0.0, 0.35, 1.0), (0.4, 0.0, 1.0, 1.0)]:
                start = dict(t0=t_first, dur=span * k, x1=cp[0], y1=cp[1], x2=cp[2], y2=cp[3])
                x0 = np.clip([start[n] for n in free], lo, hi)
                r = least_squares(resid, x0, bounds=(lo, hi))
                if best is None or r.cost < best.cost:
                    best = r
        return full(best.x), float(np.sqrt(np.mean(resid(best.x) ** 2)))

    fits = {"settle": run({"y2": 1.0}), "launch": run({"y1": 0.0}), "free": run({})}
    constrained = min(("settle", "launch"), key=lambda k: fits[k][1])
    family = "free" if fits["free"][1] < 0.6 * fits[constrained][1] else constrained
    (t0, dur, *cp), rmse = fits[family]
    return tuple(round(float(v), 3) for v in cp), rmse, float(t0), float(dur), family


# ---------------------------------------------------------------- video io
def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
         "stream=r_frame_rate,width,height", "-show_entries", "format=duration", "-of", "json", path],
        capture_output=True, text=True, check=True).stdout
    j = json.loads(out)
    num, den = j["streams"][0]["r_frame_rate"].split("/")
    return {"fps": float(num) / float(den), "w": j["streams"][0]["width"], "h": j["streams"][0]["height"],
            "duration": float(j["format"]["duration"])}


def read_frames(path, start, end):
    cap = cv2.VideoCapture(path)
    cap.set(cv2.CAP_PROP_POS_MSEC, start * 1000)
    frames, times = [], []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        t = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000
        if t > end:
            break
        if t >= start - 1e-6:
            frames.append(f)
            times.append(t)
    cap.release()
    if not frames:
        sys.exit(f"Couldn't decode any frames from {path} at {start}s. If it's AV1 or VP9 (common from YouTube), "
                 "convert it first:\n  ffmpeg -i in.mp4 -an -c:v libx264 -crf 10 -preset veryfast out_h264.mp4")
    return frames, np.array(times)


# ---------------------------------------------------------------- cuts
def cmd_cuts(a):
    info = probe(a.video)
    out = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", a.video, "-filter:v", f"select='gt(scene,{a.threshold})',showinfo",
         "-f", "null", "-"], capture_output=True, text=True).stderr
    cuts = [float(line.split("pts_time:")[1].split()[0]) for line in out.splitlines() if "pts_time:" in line]
    bounds = [0.0] + cuts + [info["duration"]]
    shots = np.diff(bounds)
    shots = shots[shots > 0.08]
    res = {
        "video": os.path.basename(a.video),
        "duration_s": round(info["duration"], 2),
        "cuts": len(cuts),
        "cuts_per_minute": round(len(cuts) / info["duration"] * 60, 1),
        "avg_shot_s": round(float(shots.mean()), 2),
        "median_shot_s": round(float(np.median(shots)), 2),
        "shortest_s": round(float(shots.min()), 2),
        "longest_s": round(float(shots.max()), 2),
        "cut_times_s": [round(c, 2) for c in cuts],
    }
    print(json.dumps(res, indent=2))
    print("\nNote: scene detection also fires on big in-shot changes (flashes, wipes). "
          "Skim cut_times_s and drop false positives if the numbers look off.", file=sys.stderr)


# ---------------------------------------------------------------- frames
def cmd_frames(a):
    frames, times = read_frames(a.video, a.start, a.end)
    os.makedirs(a.out, exist_ok=True)
    for i, (f, t) in enumerate(zip(frames, times)):
        if i % a.every == 0:
            g = f.copy()
            for x in range(0, g.shape[1], 100):  # light grid to read ROI coordinates
                cv2.line(g, (x, 0), (x, g.shape[0]), (80, 80, 80), 1)
                cv2.putText(g, str(x), (x + 2, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 200, 255), 1)
            for y in range(0, g.shape[0], 100):
                cv2.line(g, (0, y), (g.shape[1], y), (80, 80, 80), 1)
                cv2.putText(g, str(y), (2, y + 14), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 200, 255), 1)
            cv2.imwrite(os.path.join(a.out, f"t{t:08.3f}.jpg"), g)
    print(f"Wrote frames to {a.out}/ (grid every 100px, labels in pixels). Use them to choose --roi x,y,w,h.")


# ---------------------------------------------------------------- track
def measure_frame(roi, bg, thresh):
    """Sub-pixel position and size of whatever differs from the background inside the ROI."""
    diff = cv2.absdiff(roi, bg).max(axis=2).astype(np.float64)
    amount = float(diff[diff > 8].sum())  # fades: total contrast against background, ignoring noise
    w = np.where(diff > thresh * 0.5, diff, 0.0)  # weights: anti-aliased edges count partially
    total = w.sum()
    if (diff > thresh).sum() < 4 or total <= 0:
        return None, amount
    ys = np.arange(w.shape[0])[:, None]
    xs = np.arange(w.shape[1])[None, :]
    cy = float((w * ys).sum() / total)
    cx = float((w * xs).sum() / total)
    sy = float(np.sqrt((w * (ys - cy) ** 2).sum() / total))
    sx = float(np.sqrt((w * (xs - cx) ** 2).sum() / total))
    return {"x": cx, "y": cy, "scale": float(np.hypot(sx, sy))}, amount


def cmd_track(a):
    info = probe(a.video)
    frames, times = read_frames(a.video, a.start, a.end)
    if len(frames) < 4:
        sys.exit("Not enough frames in that range.")
    x, y, w, h = [int(v) for v in a.roi.split(",")]
    rois = [f[y:y + h, x:x + w] for f in frames]

    # Background: a plain frame from before the element appears (--bg-time), or the per-pixel
    # median of the range's first/last frames, whichever is set. Default: first frame for opacity,
    # and the colour of the ROI's border for position moves.
    if a.bg_time is not None:
        bf, _ = read_frames(a.video, a.bg_time, a.bg_time + 0.05)
        bg = bf[0][y:y + h, x:x + w]
    else:
        border = np.concatenate([rois[-1][0], rois[-1][-1], rois[-1][:, 0], rois[-1][:, -1]])
        bg = np.full_like(rois[0], np.median(border, axis=0).astype(np.uint8))

    vals = []
    for r in rois:
        m, amount = measure_frame(r, bg, a.threshold)
        if a.prop == "opacity":
            vals.append(amount)
        elif m is None:
            vals.append(np.nan)
        else:
            vals.append(m[a.prop])
    vals = np.array(vals, dtype=float)
    ok = ~np.isnan(vals)
    if ok.sum() < 4:
        sys.exit("Couldn't find the element in the ROI. Try a lower --threshold or set --bg-time.")
    vals = np.interp(np.arange(len(vals)), np.nonzero(ok)[0], vals[ok])

    v0, v1 = np.median(vals[:3]), np.median(vals[-3:])
    total = v1 - v0
    if abs(total) < 1e-6:
        sys.exit("The value didn't change across the range. Widen --start/--end or pick another --prop.")
    p = (vals - v0) / total

    # Fit start time, duration and curve together. Cropping at "99% done" would cut off the long,
    # nearly invisible tail of ease-out curves and make every move look shorter and harsher.
    curve, rmse, t0, dur, family = fit_move(times, p)
    m = (times >= t0) & (times <= t0 + dur)
    near = nearest_presets((times[m] - t0) / dur, p[m])
    overshoot = float(max(p.max() - 1, 0))
    nframes = int(m.sum())
    res = {
        "video": os.path.basename(a.video),
        "fps": round(info["fps"], 2),
        "prop": a.prop,
        "change": round(float(total), 1),
        "change_unit": "px" if a.prop in ("x", "y", "scale") else "relative",
        "change_px_at_1080p": round(float(total) * 1080 / info["h"], 1) if a.prop in ("x", "y", "scale") else None,
        "starts_at_s": round(float(t0), 3),
        "duration_ms": round(dur * 1000),
        "frames": nframes,
        "cubic_bezier": f"cubic-bezier({curve[0]}, {curve[1]}, {curve[2]}, {curve[3]})",
        "fit_rmse": round(rmse, 4),
        "curve_family": family,
        "nearest_presets": [{"name": n, "rmse": round(s, 4)} for s, n in near],
        "overshoot": round(overshoot, 3),
    }
    if nframes < 12:
        res["warning"] = "Under 12 frames of motion: the curve fit is rough. Prefer 60fps sources or longer moves."
    if rmse > 0.05:
        res["warning_fit"] = "Poor fit (rmse > 0.05). The move may be a spring, have two stages, or the ROI catches other motion."
    print(json.dumps(res, indent=2))

    if a.plot:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(6, 4.2), dpi=120)
        tn = (times - t0) / dur
        ax.plot(tn, p, "o", ms=3.5, color="#1f2937", label="measured")
        ts = np.linspace(0, 1, 200)
        ax.plot(ts, bezier(ts, *curve), "-", lw=2, color="#6e56cf", label=f"fit {res['cubic_bezier']}")
        n0 = near[0][1]
        ax.plot(ts, bezier(ts, *PRESETS[n0]), "--", lw=1.2, color="#9ca3af", label=f"nearest: {n0}")
        ax.set_xlabel(f"time (0 → {res['duration_ms']} ms)")
        ax.set_ylabel(f"progress ({a.prop})")
        ax.set_title(f"{res['video']} @ {res['starts_at_s']}s", fontsize=10)
        ax.grid(alpha=0.25)
        ax.legend(fontsize=7.5, loc="lower right")
        fig.tight_layout()
        fig.savefig(a.plot)
        print(f"Plot saved to {a.plot}", file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("cuts", help="shot lengths and cut rate")
    c.add_argument("video")
    c.add_argument("--threshold", type=float, default=0.3, help="scene-change sensitivity, 0-1 (default 0.3)")
    c.set_defaults(fn=cmd_cuts)

    f = sub.add_parser("frames", help="export gridded frames to choose an ROI")
    f.add_argument("video")
    f.add_argument("--start", type=float, required=True)
    f.add_argument("--end", type=float, required=True)
    f.add_argument("--every", type=int, default=3, help="keep every Nth frame")
    f.add_argument("--out", default="frames")
    f.set_defaults(fn=cmd_frames)

    t = sub.add_parser("track", help="track one element and fit its easing")
    t.add_argument("video")
    t.add_argument("--start", type=float, required=True, help="seconds, a little before the move starts")
    t.add_argument("--end", type=float, required=True, help="seconds, a little after the move settles")
    t.add_argument("--roi", required=True, help="x,y,w,h in pixels: a box the element stays inside for the whole move")
    t.add_argument("--prop", choices=["y", "x", "scale", "opacity"], default="y")
    t.add_argument("--threshold", type=int, default=40, help="pixel difference that counts as the element (0-255)")
    t.add_argument("--bg-time", type=float, help="time (s) of a frame where the ROI shows only background")
    t.add_argument("--plot", help="save a PNG of measured vs fitted curve")
    t.set_defaults(fn=cmd_track)

    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
