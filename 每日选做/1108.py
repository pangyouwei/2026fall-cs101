t = int(input())


def dfs(i: int, side: int) -> int:
    if i == N + 1:
        return 0
    key = (i, side)
    if key in memo.keys():
        return memo[key]

    best = 10 ** 6
    m = 1
    while m <= N + 1 - i:
        if platforms[i][-1] - platforms[i + m][-1] <= MAX:
            if platforms[i + m][0] <= platforms[i][side] <= platforms[i + m][1]:
                if m == N + 1 - i:  # 防止落地后还往两边走
                    best = platforms[i][-1] - platforms[i + m][-1]
                else:
                    best = platforms[i][-1] - platforms[i + m][-1] + min(
                        platforms[i][side] - platforms[i + m][0] + dfs(i + m, side=0),
                        platforms[i + m][1] - platforms[i][side] + dfs(i + m, side=1))
                break
        m += 1

    memo[key] = best
    return best


for _ in range(t):
    N, X, Y, MAX = map(int, input().split())
    memo = {}  # 记忆化（类似于矩阵dfs里面的visited列表）
    platforms = [(X, X, Y)]
    for _ in range(N):
        x1, x2, h = map(int, input().split())
        platforms.append((x1, x2, h))
    platforms.sort(key=lambda p: p[-1], reverse=True)
    platforms.append((-20000, 20000, 0))
    start = next(i for i, p in enumerate(platforms) if p == (X, X, Y))
    print(dfs(start, side=0))
