import sys

for l in sys.stdin:
    a, b = l.split()
    print(f"{float(a)/float(b):.2f}")