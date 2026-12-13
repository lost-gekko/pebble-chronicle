import math
for y in range(320):
    t = y / 320.0
    draw.line((0, y, 512, y), fill=(int(12+t*18), int(18+t*26), int(34+t*28)))
branches = [(256.0, 305.0, -math.pi/2, 74.0, 7)]
for _ in range(180):
    if not branches:
        break
    x, y, ang, ln, depth = branches.pop()
    nx = x + math.cos(ang) * ln
    ny = y + math.sin(ang) * ln
    col = (127, 212, 168) if depth <= 2 else ((104, 197, 219) if depth <= 4 else (92, 84, 78))
    draw.line((x, y, nx, ny), fill=col, width=max(1, depth))
    if depth <= 2:
        draw.ellipse((nx-4, ny-4, nx+4, ny+4), fill=(246, 201, 93))
    if depth > 1:
        spread = 0.42 + (45966 % 3) * 0.05
        branches.append((nx, ny, ang - spread, ln * 0.72, depth - 1))
        branches.append((nx, ny, ang + spread * 0.92, ln * 0.70, depth - 1))