"""Fit a damped spring (stiffness, damping, mass 1) to a move that overshoots.
Usage: fit_spring.py FILM START END x,y,w,h PROP THRESHOLD BG_TIME   (PROP: x, y or scale)"""
import os
import cv2, numpy as np, sys, json
from scipy.optimize import least_squares
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import measure as m
v,t0,t1,roi,prop,thr,bgt = sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4],sys.argv[5],int(sys.argv[6]),float(sys.argv[7])
frames,times = m.read_frames(v,t0,t1); x,y,w,h=map(int,roi.split(','))
bf,_ = m.read_frames(v,bgt,bgt+0.05); bg=bf[0][y:y+h,x:x+w]
vals=np.array([m.measure_frame(f[y:y+h,x:x+w],bg,thr)[0][prop] for f in frames])
p=(vals-np.median(vals[:3]))/(np.median(vals[-3:])-np.median(vals[:3]))
def spring(c,t):
    ts,k,c_ = c; tt=np.clip(t-ts,0,None)
    wn=np.sqrt(k); z=c_/(2*wn)
    if z<1:
        wd=wn*np.sqrt(1-z*z); return 1-np.exp(-z*wn*tt)*(np.cos(wd*tt)+z*wn/wd*np.sin(wd*tt))
    return 1-np.exp(-wn*tt)*(1+wn*tt)
best=None
for k0 in (100,200,400):
    for c0 in (15,25,35):
        r=least_squares(lambda c: spring(c,times)-p,[times[np.argmax(p>0.02)]-0.03,k0,c0],bounds=([t0,10,1],[t1,3000,200]))
        if best is None or r.cost<best.cost: best=r
ts,k,c_=best.x; z=c_/(2*np.sqrt(k)); tt=np.linspace(0,3,3000)
s=spring([0,k,c_],tt); settle=tt[np.nonzero(np.abs(s-1)>0.01)[0][-1]]
print(json.dumps({"starts_at_s":round(ts,3),"stiffness":round(k),"damping":round(c_,1),"mass":1,"damping_ratio":round(z,2),
 "overshoot_pct":round((s.max()-1)*100,1),"settles_within_1pct_ms":round(settle*1000),"rmse":round(float(np.sqrt(np.mean(best.fun**2))),4)}))
