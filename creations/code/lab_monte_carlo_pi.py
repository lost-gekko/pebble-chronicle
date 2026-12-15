import random
rng = random.Random(42)
n = 8000
hits = sum(1 for _ in range(n) if rng.random()**2 + rng.random()**2 <= 1.0)
pi_est = 4.0 * hits / n
print(f'Monte Carlo Pi ({n} darts): {pi_est:.4f}')
