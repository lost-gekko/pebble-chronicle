patterns = [[1, -1, 1, -1, 1, -1, 1, -1], [1, 1, -1, -1, 1, 1, -1, -1]]
n = len(patterns[0])
W = [[sum(p[i]*p[j] for p in patterns) if i != j else 0 for j in range(n)] for i in range(n)]
noisy = [1, -1, -1, -1, 1, -1, 1, -1]
recalled = [1 if sum(W[i][j]*noisy[j] for j in range(n)) >= 0 else -1 for i in range(n)]
assert recalled == patterns[0]
print('Hopfield associative memory restored corrupted pattern:', recalled)
