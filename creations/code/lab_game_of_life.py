glider = {(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)}
def step(cells):
    counts = {}
    for x, y in cells:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx or dy:
                    counts[(x+dx, y+dy)] = counts.get((x+dx, y+dy), 0) + 1
    return {p for p, c in counts.items() if c == 3 or (c == 2 and p in cells)}
cur = glider
for _ in range(4):
    cur = step(cur)
print('Glider translated after 4 generations:', sorted(cur))
