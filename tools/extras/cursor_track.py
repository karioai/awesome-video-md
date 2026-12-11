"""Track a large round cursor (a soft white disc) and fit the easing of each move.
Usage: cursor_track.py FILM START END [PATH.npy] [single]
  Default: splits the range into separate moves automatically (quick look).
  single:  fits START..END as one move; use a window from just before the move to just after it settles (most accurate).
  Edit minRadius/maxRadius for your cursor size."""
import os
import cv2, numpy as np, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from measure import fit_move, nearest_presets
v,t0,t1 = sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
cap=cv2.VideoCapture(v); fps=cap.get(cv2.CAP_PROP_FPS); cap.set(cv2.CAP_PROP_POS_FRAMES,round(t0*fps))
T,P,R=[],[],[]; prev=None
for i in range(int((t1-t0)*fps)):
    ok,f=cap.read()
    if not ok: break
    g=cv2.GaussianBlur(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(5,5),0)
    cs=cv2.HoughCircles(g,cv2.HOUGH_GRADIENT,dp=1.2,minDist=120,param1=80,param2=22,minRadius=50,maxRadius=95)
    best=None
    if cs is not None:
        for x,y,r in cs[0]:
            x,y,r=int(x),int(y),int(r)
            mask=np.zeros_like(g); cv2.circle(mask,(x,y),max(r-3,2),255,-1)
            ring=np.zeros_like(g); cv2.circle(ring,(x,y),r+8,255,-1); cv2.circle(ring,(x,y),r+2,0,-1)
            inside=cv2.mean(g,mask)[0]; outside=cv2.mean(g,ring)[0]
            sd=cv2.meanStdDev(g,mask=mask)[1][0][0]
            if inside>190 and inside-outside>50 and sd<30:
                d=0 if prev is None else np.hypot(x-prev[0],y-prev[1])
                score=d
                if best is None or score<best[0]: best=(score,x,y,r)
    t=t0+i/fps
    if best: prev=(best[1],best[2]); T.append(t); P.append(prev); R.append(best[3])
T=np.array(T); P=np.array(P,float); np.save(sys.argv[4] if len(sys.argv)>4 else "cursor_path.npy", np.c_[T,P]); 
print("detected",len(T),"of",int((t1-t0)*fps),"frames; radius median",np.median(R) if R else None, file=sys.stderr)
if len(sys.argv)>5 and sys.argv[5]=="single":
    keep=np.r_[True, np.hypot(*np.diff(P,axis=0).T)<150]; T,P=T[keep],P[keep]   # drop jumps to false detections
    dist=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; prog=dist/dist[-1]
    cp,rmse,ts,dur,fam=fit_move(T,prog); w=(T>=ts)&(T<=ts+dur)
    print(json.dumps({"t":round(ts,2),"px":round(float(np.hypot(*(P[-1]-P[0])))),"ms":round(dur*1000),"bezier":cp,"family":fam,
                      "rmse":round(rmse,3),"nearest":[n for _,n in nearest_presets((T[w]-ts)/dur,prog[w],2)]}))
    sys.exit()
# segment moves: speed > 2px/frame
sp=np.r_[0,np.hypot(*np.diff(P,axis=0).T)/np.maximum(np.diff(T)*fps,1)]
moving=sp>2.0
segs=[];i=0
while i<len(T):
    if moving[i]:
        j=i
        while j+1<len(T) and (moving[j+1] or (j+2<len(T) and moving[j+2])): j+=1
        segs.append((max(i-3,0),min(j+3,len(T)-1))); i=j+1
    else: i+=1
out=[]
for a,b in segs:
    tt=T[a:b+1]; pp=P[a:b+1]
    dist=np.r_[0,np.cumsum(np.hypot(*np.diff(pp,axis=0).T))]
    if dist[-1]<60 or len(tt)<6: continue
    prog=dist/dist[-1]
    cp,rmse,ts,dur,fam=fit_move(tt,prog)
    straight=np.hypot(*(pp[-1]-pp[0]))/dist[-1]
    out.append({"t":round(ts,2),"px":round(float(dist[-1])),"ms":round(dur*1000),"bezier":cp,"family":fam,"rmse":round(rmse,3),
                "nearest":nearest_presets((tt[(tt>=ts)&(tt<=ts+dur)]-ts)/dur,prog[(tt>=ts)&(tt<=ts+dur)],1)[0][1],"straightness":round(float(straight),2)})
for o in out: print(json.dumps(o))
