a, b = 1, 1
ratios = []
for _ in range(10):
    ratios.append(round(b / a, 5))
    a, b = b, a + b
print('Fibonacci ratios converge toward phi:', ratios[-4:])
