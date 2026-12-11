"""Typewriter titles: when each character lands, and whether the cursor is showing.
Usage: type_on.py FILM START END   (prints a line each time the text or cursor changes)
Assumes light text on a dark background, centred vertically."""
import os
import cv2, numpy as np, sys
v, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
cap = cv2.VideoCapture(v); fps = cap.get(cv2.CAP_PROP_FPS)
cap.set(cv2.CAP_PROP_POS_FRAMES, int(t0*fps))
rows=[]
for i in range(int((t1-t0)*fps)):
    ok,f=cap.read()
    if not ok: break
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
    band=g[g.shape[0]//2-40:g.shape[0]//2+40]
    cols=np.nonzero((band>90).any(axis=0))[0]
    t=t0+i/fps
    if len(cols)==0: rows.append((t,None,None,0)); continue
    # split into blobs by gaps > 3px
    gaps=np.nonzero(np.diff(cols)>3)[0]
    blobs=np.split(cols,gaps+1)
    # cursor = last blob if it is a solid block (fill ratio high)
    last=blobs[-1]; x0,x1=last[0],last[-1]
    blk=band[:,x0:x1+1]>90; fill=blk.mean() if blk.size else 0
    ys=np.nonzero(blk.any(axis=1))[0]; h=ys[-1]-ys[0]+1 if len(ys) else 0
    solid = blk[ys[0]:ys[-1]+1].mean()>0.85 if len(ys) else False
    cursor = solid
    textcols = np.concatenate(blobs[:-1]) if cursor and len(blobs)>1 else (cols if not cursor else np.array([],int))
    rows.append((t, int(textcols[-1]) if len(textcols) else None, int(textcols[0]) if len(textcols) else None, int(cursor)))
prev=None; events=[]
for t,r,l,c in rows:
    key=(r,c)
    if key!=prev: events.append((round(t,3),l,r,c)); prev=key
for e in events: print(e)
