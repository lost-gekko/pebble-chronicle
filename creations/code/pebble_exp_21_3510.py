import math
from numpy import sqrt

def water_ripples(radius):
    return math.sqrt(max(0, radius))

def wave_ripples(r):
    return water_ripples(r)

def splash(r):
    return wave_ripples(r)

print(wave_ripples(3.0))