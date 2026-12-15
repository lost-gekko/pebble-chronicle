row = [0]*15 + [1] + [0]*4
rule = {7:0, 6:1, 5:1, 4:0, 3:1, 2:1, 1:1, 0:0}
for _ in range(6):
    print(''.join('#' if c else '.' for c in row))
    row = [rule[(row[(i-1)%len(row)]<<2)|(row[i]<<1)|row[(i+1)%len(row)]] for i in range(len(row))]
