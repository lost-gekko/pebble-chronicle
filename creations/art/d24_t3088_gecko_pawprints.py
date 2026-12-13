import math, random
rng = random.Random(52579)
draw.rectangle((0, 0, 512, 320), fill=(18, 25, 34))
cols = [(127, 212, 168), (246, 201, 93), (104, 197, 219), (255, 138, 101)]
for i in range(9):
    cx = 58 + i * 50 + rng.randint(-12, 12)
    cy = 160 + int(math.sin(i * 0.8 + 1.56) * 68)
    col = cols[i % len(cols)]
    draw.ellipse((cx-14, cy-12, cx+14, cy+12), fill=col)
    for t in range(5):
        a = -1.2 + t * 0.6 + (0.3 if i % 2 else -0.3)
        tx, ty = cx + int(math.cos(a) * 24), cy + int(math.sin(a) * 24)
        draw.line((cx, cy, tx, ty), fill=col, width=4)
        draw.ellipse((tx-5, ty-5, tx+5, ty+5), fill=col)