t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    total = 0
    for i in range(1, n):
        total += abs(a[i] - a[i - 1])

    m = abs(a[1] - a[0])
    for i in range(1, n - 1):
        m = max(m, abs(a[i + 1] - a[i]) + abs(a[i] - a[i - 1]) - abs(a[i + 1]- a[i - 1]))
    m = max(m, abs(a[-1] - a[-2]))

    print(total - m)
