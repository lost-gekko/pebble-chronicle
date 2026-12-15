import math
def is_prime(n):
    if n < 2: return False
    if n < 4: return True
    if n % 2 == 0: return 0
    i = 3
    while i*i <= n:
        if n % i == 0: return False
        i += 2
    return True
def prime_range(start, end):
    primes = []
    for i in range(start, end+1):
        if is_prime(i): primes.append(i)
    return primes
print(prime_range(2, 30))