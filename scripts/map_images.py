"""Extract photos embedded in the archive PDF and assign each to the post it appears under.
Usage: python3 map_images.py tmbspaceships.pdf out_dir map.json"""
import pymupdf as f, re, json, sys, os, hashlib, bisect
d = f.open(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
date_re = re.compile(r'^(\d{1,2} [A-Z][a-z]{2} \d{4}|[A-Z][a-z]{2} \d{1,2})$')
hand_re = re.compile(r'^@\w+$')
starts, imgs = [], []
for pn, p in enumerate(d):
    lines = []
    for b in p.get_text("dict")["blocks"]:
        if b["type"] == 1:
            x0, y0, x1, y1 = b["bbox"]
            imgs.append((pn, y0, x1 - x0, b))
        else:
            for l in b["lines"]:
                t = "".join(s["text"] for s in l["spans"]).strip()
                if t: lines.append((l["bbox"][1], t))
    lines.sort()
    for k in range(len(lines) - 1):
        if hand_re.match(lines[k][1]) and date_re.match(lines[k + 1][1]):
            starts.append((pn, lines[k][0], lines[k][1], lines[k + 1][1]))
keys = [(s[0], s[1]) for s in starts]
assign, seen = {}, {}
for pn, y, dw, b in imgs:
    if dw < 60 or pn == 0: continue          # avatars, icons, header media grid
    k = bisect.bisect_right(keys, (pn, y)) - 1
    if k < 0: continue
    data = b["image"]; h = hashlib.sha1(data).hexdigest()[:16]
    name = f"{h}.{b['ext']}"
    if h not in seen:
        open(os.path.join(out, name), "wb").write(data); seen[h] = name
    lst = assign.setdefault(k, [])
    if name not in lst: lst.append(name)
json.dump(dict(starts=starts, assign=assign), open(sys.argv[3], "w"))
print("starts", len(starts), "posts with images", len(assign), "unique images", len(seen))
