n = int(input())
a = list(map(int, input().split()))

ans = 1
for x in reversed(a):
    if x < 0:
        ans += -x
    else:
        ans -= x
        ans = max(ans, 1)

print(ans)
