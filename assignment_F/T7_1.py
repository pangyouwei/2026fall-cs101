t = int(input())

for _ in range(t):
    N, X, Y, MAX = map(int, input().split())
    INF = float('inf')
    p = [(-20001, 20001, 0)]  # 最终会有(N+2)个元素
    for _ in range(N):
        x1, x2, h = map(int, input().split())
        p.append((x1, x2, h))
    p.append((X, X, Y))
    p.sort(key=lambda plt: plt[-1])

    # dp[i][0/1] 表示从第i个平台的左/右边到地面的最短时间
    dp = [[INF] * 2 for _ in range(N + 2)]
    dp[0][0] = dp[0][1] = 0
    for i in range(1, N + 2):
        for j in range(i, -1, -1):
            if 0 < p[i][-1] - p[j][-1] <= MAX and p[j][0] <= p[i][0] <= p[j][1]:
                if p[j][-1] == 0:
                    dp[i][0] = p[i][-1]
                else:
                    dp[i][0] = (p[i][-1] - p[j][-1]) + min(dp[j][0] + (p[i][0] - p[j][0]), dp[j][1] + (p[j][1] - p[i][0]))
                break
        for j in range(i, -1, -1):
            if 0 < p[i][-1] - p[j][-1] <= MAX and p[j][0] <= p[i][1] <= p[j][1]:
                if p[j][-1] == 0:
                    dp[i][1] = p[i][-1]
                else:
                    dp[i][1] = (p[i][-1] - p[j][-1]) + min(dp[j][0] + (p[i][1] - p[j][0]), dp[j][1] + (p[j][1] - p[i][1]))
                break

    print(dp[-1][0])
