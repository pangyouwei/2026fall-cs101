n, m = map(int, input().split())
price = list(map(int, input().split()))
price_1 = sorted(price)
price_2 = sorted(price, reverse=True)
fruits = {}
for _ in range(m):
    fruit = input()
    if fruit in fruits:
        fruits[fruit] += 1
    else:
        fruits[fruit] = 1
fruits = dict(sorted(fruits.items(), key=lambda x: x[1], reverse=True))

ans_1 = 0
i = 0
for num in fruits.values():
    ans_1 += num * price_1[i]
    i += 1
ans_2 = 0
j = 0
for num in fruits.values():
    ans_2 += num * price_2[j]
    j += 1

print(ans_1, ans_2)
