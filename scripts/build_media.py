"""Turn map_images.py output into data/media/NNN.webp and data/media.json.
Usage: python3 build_media.py img_dir map.json out_media_dir out_media.json
media.json maps post number (data/tweets.json field `i`) to a list of photo filenames."""
import json, os, sys
from PIL import Image
src, mp, out, mj = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
assign = json.load(open(mp))["assign"]           # keys: 0-based post index
ren, media, n = {}, {}, 0
for k in sorted(assign, key=int):
    names = []
    for f in assign[k]:
        if f not in ren:
            n += 1; ren[f] = f"{n:03d}.webp"
            im = Image.open(os.path.join(src, f))
            im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
            im.save(os.path.join(out, ren[f]), "WEBP", quality=78, method=5)
        names.append(ren[f])
    media[str(int(k) + 1)] = names
json.dump(media, open(mj, "w"), separators=(",", ":"))
print(n, "photos on", len(media), "posts")
