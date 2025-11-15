n = int(input())
if n>0 and n<3 or n==12:
    print("Winter")
elif n>2 and n<6:
    print("Spring")
elif n>5 and n<9:
    print("Summer")
else:
    print("Autumn")