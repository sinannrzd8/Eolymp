a, b = map(int, input().split())
for i in range(a, b+1):
    if i<=b and i%2!=0:
        print(i)