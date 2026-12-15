s = 'F'
rules = {'F': 'F[+F]F[-F]F'}
for gen in range(3):
    s = ''.join(rules.get(ch, ch) for ch in s)
print(f'L-system gen 3 length={len(s)}, branches={s.count("[")}:', s[:48])
