import math
from functools import lru_cache

n, q = map(int, input().split())
c = list(map(int, input().split()))
must = [v for v in c if v >= 2]
must.sort(reverse=True)
m = len(must)
free = n - m
ini = 1
for v in must:
    ini *= v
for _ in range(q):
    t = int(input())
    divisors = []
    r = math.isqrt(t)
    for i in range(1, r + 1):
        if t % i == 0:
            divisors.append(i)
            if i * i != t:
                divisors.append(t // i)
    divisors.sort()


    @lru_cache(maxsize=None)
    def dfs(idx: int, remaining: int) -> bool:
        if idx == m:
            return remaining == 1 or free >= 1
        for d in divisors:
            if d > remaining:
                break
            if remaining % d == 0 and d >= must[idx]:
                if dfs(idx + 1, remaining // d):
                    return True
        return False


    if ini > t:
        print("No")
    elif t == ini:
        print("Yes")
    else:
        if free == n:
            print("Yes")
        else:
            print("Yes" if dfs(0, t) else "No")
