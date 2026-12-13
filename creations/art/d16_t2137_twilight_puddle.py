import math, random
rng = random.Random(36412)
for y in range(200):
    t = y / 200.0
    r = int(16 + t * 58)
    g = int(28 + t * 62)
    b = int(56 + t * 54)
    draw.line((0, y, 512, y), fill=(r, g, b))
for _ in range(55):
    sx, sy = rng.randint(8, 504), rng.randint(8, 140)
    draw.ellipse((sx-1, sy-1, sx+1, sy+1), fill=(235, 244, 255))
mx = 160 + (36412 * 37) % 200
draw.ellipse((mx-34, 42, mx+34, 110), fill=(252, 226, 152))
ridge = [(0, 200)]
for x in range(0, 520, 16):
    h = 152 + int(math.sin(x * 0.018 + 0.00) * 24 + math.cos(x * 0.045) * 14)
    ridge.append((x, h))
ridge.append((512, 200))
draw.polygon(ridge, fill=(24, 38, 52))
for y in range(200, 320):
    t = (y - 200) / 120.0
    draw.line((0, y, 512, y), fill=(int(20 + t*10), int(42 + t*16), int(62 + t*12)))
    w = int(34 * (1.0 - t * 0.5) + math.sin(y * 0.55) * 10)
    if y % 4 == 0:
        draw.line((mx - w, y, mx + w, y), fill=(244, 212, 134), width=2)