a, b, c = 0, 0, 0
lst = input().split(";")
lst.pop()

for x in lst:
    y = list(x)
    if y[0] == "a":
        a = int(y[-1])
    elif y[0] == "b":
        b = int(y[-1])
    elif y[0] == "c":
        c = int(y[-1])

print(a, b, c)
