n = 60
sieve = [True] * (n + 1)
for p in range(2, int(n**0.5) + 1):
    if sieve[p]:
        for m in range(p * p, n + 1, p):
            sieve[m] = False
primes = [i for i in range(2, n + 1) if sieve[i]]
print(f'Found {len(primes)} primes <= {n}:', primes[:12])
