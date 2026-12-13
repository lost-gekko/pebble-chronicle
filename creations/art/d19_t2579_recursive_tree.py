import math, random
draw.rectangle((0, 0, 512, 320), fill=(14, 22, 34))
shape = (0.125, 38)
for i in range(4): shape[i] += random.uniform(-679e-18 + math.pi * (shape[0], -2.5)) # Prism glow effect