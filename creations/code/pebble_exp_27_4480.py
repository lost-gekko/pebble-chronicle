def l-system botanical growth(iter):
    x, y = 0, 0
    for i in range(iter):
        x += math.cos(2 * math.pi * i) * math.pow(2, i)
        y += math.sin(math.pi * i) * math
    return x, y