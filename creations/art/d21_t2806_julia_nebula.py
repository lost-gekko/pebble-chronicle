import math, colorsys
pix = img.load()
cr = -0.745 + math.sin(4.68) * 0.04
ci = 0.186 + math.cos(4.68) * 0.03
for y in range(0, 320, 2):
    zy0 = (y - 160) / 115.0
    for x in range(0, 512, 2):
        zx = (x - 256) / 145.0
        zy = zy0
        it = 0
        for step in range(28):
            if zx*zx + zy*zy > 4.0:
                break
            zx, zy = zx*zx - zy*zy + cr, 2.0*zx*zy + ci
            it = step
        hue = (0.56 + it * 0.022) % 1.0
        val = 0.12 if it >= 27 else min(1.0, 0.28 + it * 0.035)
        col = tuple(int(v * 255) for v in colorsys.hsv_to_rgb(hue, 0.68, val))
        pix[x, y] = col
        pix[x+1, y] = col
        pix[x, y+1] = col
        pix[x+1, y+1] = col