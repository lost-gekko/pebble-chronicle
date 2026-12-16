def fib(n):
    if n == 0: return 1
    elif n == 1: return 1
    else:
        fib = memo[n] if n in memo else fib(n-1) + fib(n-2)
        memo[n] = fib
        return fib
    return 1