# Keys the page's navy out of a native render: python -I tools/icon_key.py <raw.png> <size N> <out.png>
# The page colours a pixel as glow over navy, so out = a*c + (1-a)*bg; alpha is the largest per-channel lift over the
# navy, colour is un-mixed from it, and composited back over the navy the icon reproduces the render exactly.
import sys
from PIL import Image

BG = (6, 8, 30)  # wire palette stop 0, the page's background
raw, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
im = Image.open(raw).convert('RGB')
w, h = im.size
x0, y0 = (w - n) // 2, (h - n) // 2
im = im.crop((x0, y0, x0 + n, y0 + n))
px = im.load()
res = Image.new('RGBA', (n, n))
rp = res.load()
edge = max(2.0, n * 0.06)  # soft fade over the outer 6% so clipped glow never shows a hard square
for y in range(n):
    for x in range(n):
        p = px[x, y]
        a = max(0.0, max((p[i] - BG[i]) / (255 - BG[i]) for i in range(3)))
        if a < 3 / 255:  # dither noise on the background
            rp[x, y] = (0, 0, 0, 0)
            continue
        c = tuple(int(round(min(255, max(0, (p[i] - (1 - a) * BG[i]) / a)))) for i in range(3))
        d = min(x + 0.5, y + 0.5, n - x - 0.5, n - y - 0.5)
        f = min(1.0, d / edge)
        rp[x, y] = c + (int(round(255 * a * f)),)
res.save(out)
print('wrote', out, n)
