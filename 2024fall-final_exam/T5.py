t = int(input())

for _ in range(t):
    l, r, x = map(int, input().split())
    a, b = map(int, input().split())
    d = abs(a - b)
    if a > b:
        a, b = b, a

    # 答案只可能是-1/1/2/3！
    if a == b:
        print(0)
    elif d >= x:
        print(1)
    elif a - l >= x or r - b >= x:
        print(2)
    elif (a - l >= x and r - b >= x) or (r - a >= x and b - l >= x):
        print(3)
    else:
        print(-1)
