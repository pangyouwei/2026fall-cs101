while True:
    n = int(input())
    if n == 0:
        break

    t = list(map(int, input().split()))
    t.sort()
    k = list(map(int, input().split()))
    k.sort()

    ans = 0
    l1, r1 = 0, n - 1
    l2, r2 = 0, n - 1

