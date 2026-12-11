"""Camera zoom, pan and roll across one shot, from tracked image features.
Usage: camera_motion.py FILM START END [OUT.npy]   (keep START..END inside a single shot)"""
import os
import cv2, numpy as np, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from measure import bezier, PRESETS
v, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
cap = cv2.VideoCapture(v); fps = cap.get(cv2.CAP_PROP_FPS)
cap.set(cv2.CAP_PROP_POS_FRAMES, round(t0*fps))
ok, f = cap.read(); prev = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
S, X, Y, R = [1.0], [0.0], [0.0], [0.0]; s=1; x=y=r=0
n = int((t1-t0)*fps)
for i in range(n):
    ok, f = cap.read()
    if not ok: break
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
    p0 = cv2.goodFeaturesToTrack(prev, 400, 0.01, 12)
    if p0 is None or len(p0) < 8:
        S.append(s); X.append(x); Y.append(y); R.append(r); prev=g; continue
    p1, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, p0, None, winSize=(21,21), maxLevel=3)
    good = st.ravel()==1
    A, inl = cv2.estimateAffinePartial2D(p0[good], p1[good], method=cv2.RANSAC, ransacReprojThreshold=2)
    if A is not None:
        sc = np.hypot(A[0,0], A[1,0]); s*=sc; x+=A[0,2]; y+=A[1,2]; r+=np.degrees(np.arctan2(A[1,0],A[0,0]))
    S.append(s); X.append(x); Y.append(y); R.append(r); prev = g
t = np.arange(len(S))/fps
S,X,Y,R = map(np.array,(S,X,Y,R))
def speed_profile(arr):
    d = np.abs(np.gradient(arr))
    k = max(len(d)//5,1)
    thirds = [float(np.mean(d[i*k:(i+1)*k])) for i in range(5)]
    m = max(thirds) or 1
    return [round(q/m,2) for q in thirds]
out = {"span_s": round(t[-1],2),
       "zoom_total_pct": round((S[-1]-1)*100,1), "pan_x_px": round(X[-1],0), "pan_y_px": round(Y[-1],0), "roll_deg": round(R[-1],2),
       "zoom_speed_by_fifth": speed_profile(np.log(S)), "pan_speed_by_fifth": speed_profile(np.hypot(X,Y))}
print(json.dumps(out))
np.save(sys.argv[4] if len(sys.argv)>4 else "cam.npy", np.vstack([t,S,X,Y,R]))
