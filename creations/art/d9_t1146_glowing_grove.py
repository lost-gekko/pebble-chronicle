import math, random
rng = random.Random(19548)
for y in range(320):
    t = y / 320.0
    draw.line((0, y, 512, y), fill=(int(12+t*14), int(22+t*30), int(34+t*24)))
draw.ellipse((-40, 235, 552, 370), fill=(24, 52, 48))
cols = [(88, 201, 138), (104, 197, 219), (199, 146, 234), (246, 201, 93)]
for i in range(7):
    mx = 62 + i * 64 + rng.randint(-12, 12)
    mh = rng.randint(58, 128)
    mw = rng.randint(28, 48)
    by = 262 + (i % 3) * 12
    c = cols[i % len(cols)]
    draw.rectangle((mx-7, by-mh, mx+7, by), fill=(196, 216, 214))
    draw.pieslice((mx-mw, by-mh-mw//2, mx+mw, by-mh+mw//2), 180, 360, fill=c)
    for s in range(4):
        sx = mx - mw//2 + s * (mw//3)
        sy = by - mh - mw//5
        draw.ellipse((sx-3, sy-3, sx+3, sy+3), fill=(245, 252, 255))
for _ in range(35):
    fx, fy = rng.randint(20, 492), rng.randint(30, 250)
    draw.ellipse((fx-2, fy-2, fx+2, fy+2), fill=(250, 232, 142))