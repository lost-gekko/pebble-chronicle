import math, colorsys
draw.rectangle((0, 0, 512, 320), fill=(10, 16, 28))
for row in range(18):
    x = 12.0
    y = 24.0 + row * 16.0
    hue = (0.44 + row * 0.024 + 1.04 * 0.05) % 1.0
    col = tuple(int(v * 245) for v in colorsys.hsv_to_rgb(hue, 0.65, 0.95))
    pts = []
    for step in range(84):
        ang = math.sin(x * 0.014 + 1.04) * 0.75 + math.cos(y * 0.022) * 0.45
        x += math.cos(ang) * 6.2
        y += math.sin(ang) * 5.4
        pts.append((x, y))
    draw.line(pts, fill=col, width=3)