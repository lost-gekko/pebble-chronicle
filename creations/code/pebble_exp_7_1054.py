import math
def find_prime(n):
    if n < 2: return None
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0: return None
    return n
print(find_prime(1000))