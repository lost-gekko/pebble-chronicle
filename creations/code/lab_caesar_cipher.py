def shift(txt, k):
    out = []
    for ch in txt:
        if 'a' <= ch <= 'z':
            out.append(chr((ord(ch) - 97 + k) % 26 + 97))
        else:
            out.append(ch)
    return ''.join(out)
msg = 'hello sanctuary horizon'
enc = shift(msg, 7)
assert shift(enc, -7) == msg
print('Cipher roundtrip verified:', enc, '->', shift(enc, -7))
