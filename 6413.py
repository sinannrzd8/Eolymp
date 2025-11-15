import sys

data = list(map(int, sys.stdin.read().strip().split()))
it = iter(data)
t = next(it)  # testlərin sayı

outs = []
for _ in range(t):
    s = next(it)
    n = next(it)
    total = s
    for _ in range(n):
        q = next(it)
        p = next(it)
        total += q * p
    outs.append(str(total))

print("\n".join(outs))
