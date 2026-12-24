n = int(input())
hp = list(map(int, input().split()))
time = list(map(int, input().split()))

# dp[j]代表A和B一起打败前j只怪物A至少要掉的血
INF = float('inf')
dp = [INF] * (n + 1)
dp[0] = 0
for i in range(n):
    for j in range(n, -1, -1):
        # 不是要更新dp[j]，而是用dp[j]更新他者！
        if dp[j] == INF:
            continue
        k = min(n, j + time[i] + 1)
        dp[k] = min(dp[k], dp[j] + hp[i])

print(dp[n])
