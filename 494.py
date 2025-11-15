a = input()
s = 0
sait = "AEIOUY"
for i in a:
    if i in sait:
        s = s + 1

print(s)