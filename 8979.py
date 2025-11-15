s=0
line=input()
for i in line:
    if i=='a':
        s=s+1

if s==0:
    print(-1)
else:
    print(s*'a')
    