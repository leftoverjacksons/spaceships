import pymupdf as f, re, json, sys
from collections import Counter
d=f.open(sys.argv[1])
date_re=re.compile(r'^(\d{1,2} [A-Z][a-z]{2} \d{4}|[A-Z][a-z]{2} \d{1,2})$')
hand_re=re.compile(r'^@\w+$')
starts=[]   # (page, y, handle, date)
imgs=[]     # (page, y, xref, w, h, bbox)
for pn,p in enumerate(d):
    lines=[]
    for b in p.get_text("dict")["blocks"]:
        for l in b.get("lines",[]):
            t="".join(s["text"] for s in l["spans"]).strip()
            if t: lines.append((l["bbox"][1],t))
    lines.sort()
    for k in range(len(lines)-1):
        if hand_re.match(lines[k][1]) and date_re.match(lines[k+1][1]):
            starts.append((pn,lines[k][0],lines[k][1],lines[k+1][1]))
    for im in p.get_image_info(xrefs=True):
        x0,y0,x1,y1=im['bbox']
        imgs.append((pn,y0,im['xref'],im['width'],im['height'],[round(v) for v in im['bbox']]))
print('starts',len(starts),'img draws',len(imgs),'unique xrefs',len({i[2] for i in imgs}))
# assign each image to latest start at or before (page,y)
import bisect
keys=[(s[0],s[1]) for s in starts]
assign={}
for pn,y,x,w,h,bb in imgs:
    disp_w=bb[2]-bb[0]
    if disp_w<60: continue   # avatars / icons
    k=bisect.bisect_right(keys,(pn,y))-1
    if k<0: continue
    assign.setdefault(k,[]).append(dict(xref=x,w=w,h=h,page=pn,bbox=bb))
print('starts with images',len(assign), 'images',sum(len(v) for v in assign.values()))
json.dump(dict(starts=starts,assign=assign),open(sys.argv[2],'w'))
