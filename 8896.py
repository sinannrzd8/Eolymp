a = input()
n, m = map(int, input().split())

s = a[:n] + a[m+1:]
print(s)