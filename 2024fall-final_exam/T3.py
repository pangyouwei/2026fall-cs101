n, m = map(int, input().split())
price = list(map(int, input().split()))
fruit = dict()
for _ in range(m):
    new = input()
    if new in fruit.keys():
        fruit[new] += 1
    else:
        fruit[new] = 1

price_1 = sorted(price)
price_2 = sorted(price, reverse=True)
fruit = dict(sorted(fruit.items(), key=lambda x: x[1], reverse=True))
mini = 0
maxi = 0
i = 0
for k, v in fruit.items():
    mini += v * price_1[i]
    maxi += v * price_2[i]
    i += 1

print(mini, maxi)
