import math
boids = [[0.0, 0.0, 1.0, 0.2], [2.0, 1.0, 0.8, -0.3], [-1.0, 1.5, 0.6, 0.5]]
for _ in range(10):
    cx = sum(b[0] for b in boids) / len(boids)
    cy = sum(b[1] for b in boids) / len(boids)
    for b in boids:
        b[2] += (cx - b[0]) * 0.05
        b[3] += (cy - b[1]) * 0.05
        b[0] += b[2] * 0.2; b[1] += b[3] * 0.2
spread = round(max(math.hypot(b[0]-cx, b[1]-cy) for b in boids), 3)
print('Boids flock converged spread:', spread)
