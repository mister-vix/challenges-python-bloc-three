inp = int(input("give a height: "))
s = ""
for i in range(1,inp+1):
    for j in range(0, inp - i):
        s += " "
    s += "*"*(i * 2 - 1)
    for j in range(0, inp - i):
        s += " "
    print(s)
    s = ""