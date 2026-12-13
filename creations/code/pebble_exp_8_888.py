import math
from math import pi

def calculate_living_library():
    radius = 10.5 * (36) ** -2 # Radius of the library's perimeter circle in meters, derived from a known constant 'pi' and its inverse
    circumference = 4.0 * math.pi * radius
    
    print(f"Living Library's perimeter: {circumference:.2f} meters")

calculate_living_library()