"""Fit the easing of a camera move that may be cut before it finishes.
Usage: fit_cut_move.py CAM.npy   (the file saved by camera_motion.py; the move is assumed to start at the shot start)"""
import os
import numpy as np, sys, json
from scipy.optimize import least_squares
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from measure import bezier, PRESETS
d = np.load(sys.argv[1]); t, S = d[0], d[1]
y = np.log(S); y = y - y[0]
# move starts at t=0 (shot start / entrance), may be cut before it ends: amplitude A and duration D free, y2 = 1
def model(c, tt):
    A, D, x1, y1, x2 = c
    return A * bezier(np.clip(tt / D, 0, 1), x1, y1, x2, 1.0)
best=None
for D0 in (t[-1]*1.0, t[-1]*1.5, t[-1]*2.5):
    for cp in [(0.16,1,0.3),(0.25,1,0.5),(0.33,1,0.68),(0.37,0,0.63),(0.0,0.0,0.58)]:
        r = least_squares(lambda c: model(c,t)-y, [y[-1]*1.2, D0, *cp], bounds=([-5, t[-1]*0.3, 0,-0.5,0],[5, t[-1]*6, 1,1.5,1]))
        if best is None or r.cost<best.cost: best=r
A,D,x1,y1,x2 = best.x
rmse = np.sqrt(np.mean((model(best.x,t)-y)**2))/abs(y[-1])
u = np.clip(t/D,0,1); p = y/A
near = sorted((float(np.sqrt(np.mean((bezier(u,*PRESETS[n])-p)**2))),n) for n in PRESETS if PRESETS[n][3]==1.0)[:3]
print(json.dumps({"cubic_bezier":f"cubic-bezier({x1:.3f}, {y1:.3f}, {x2:.3f}, 1)","full_move_ms":round(D*1000),
 "shot_ms":round(t[-1]*1000),"share_of_move_shown":round(t[-1]/D,2),"rel_rmse":round(float(rmse),3),
 "nearest":[n for _,n in near]}))
