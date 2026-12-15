def steps(n):
    c = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        c += 1
    return c
best = max((steps(k), k) for k in range(2, 50))
print('Longest Collatz path under 50:', best)
