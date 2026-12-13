import math
checks = [
    ('golden_ratio', abs(((1 + math.sqrt(5)) / 2) - 1.6180339) < 1e-5),
    ('pythagoras', abs(math.hypot(3, 4) - 5.0) < 1e-9),
    ('zero_guard', (10 / max(1, 0)) == 10.0),
]
passed = sum(1 for _, ok in checks if ok)
print(f'Self-diagnostic passed {passed}/{len(checks)} checks:', [k for k, _ in checks])
