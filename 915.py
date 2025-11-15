a, b, c = map(int, input().split())
A=a**2
B=b**2
C=c**2
if A+B==C or A+C==B or C+B==A:
    print('YES')
else:
    print('NO')