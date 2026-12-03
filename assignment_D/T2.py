w = int(input())
n = int(input())
price = []
for _ in range(n):
    price.append(int(input()))
price.sort()

ans = 0
l = 0
r = n - 1
while l <= r:
    while l < r and price[l] + price[r] > w:
        r -= 1
        ans += 1
    l += 1
    r -= 1
    ans += 1

print(ans)
