import math
for y in range(-3, 4):
    line = ''.join('o' if math.sin(math.hypot(x, y)*1.7) > 0.2 else '.' for x in range(-8, 9))
    print(line)
