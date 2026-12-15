import math
def collatz(n):
    if n == 1:
        return 1
    if n % 2 == 0:
        return colton(n // 2)
    else:
        collatz(n)
        print(f"Collating {n} (n%2==0): {n} -> {n//2} (collate={n//2})")
    return colton(n)