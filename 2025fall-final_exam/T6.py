N, M = map(int, input().split())
grid = []
for _ in range(N):
    grid.append(list(map(int, input().split())))

dp_normal = [[0] * M for _ in range(N)]
dp_normal[-1][-1] = grid[-1][-1]
dp = [[0] * M for _ in range(N)]
dp[-1][-1] = abs(grid[-1][-1])
for i in range(N - 1, -1, -1):
    for j in range(M - 1, -1, -1):
        if i == N - 1 and j < M - 1:
            dp_normal[i][j] = grid[i][j] + dp_normal[i][j + 1]
        if j == M - 1 and i < N - 1:
            dp_normal[i][j] = grid[i][j] + dp_normal[i + 1][j]
        if i < N - 1 and j < M - 1:
            dp_normal[i][j] = grid[i][j] + max(dp_normal[i + 1][j], dp_normal[i][j + 1])
for i in range(N - 1, -1, -1):
    for j in range(M - 1, -1, -1):
        if i == N - 1 and j < M - 1:
            if grid[i][j] < 0:
                dp[i][j] = max(- grid[i][j] + dp_normal[i][j + 1], grid[i][j] + dp[i][j + 1])
            else:
                dp[i][j] = grid[i][j] + dp[i][j + 1]
        if j == M - 1 and i < N - 1:
            if grid[i][j] < 0:
                dp[i][j] = max(- grid[i][j] + dp_normal[i + 1][j], grid[i][j] + dp[i + 1][j])
            else:
                dp[i][j] = grid[i][j] + dp[i + 1][j]
        if i < N - 1 and j < M - 1:
            if grid[i][j] < 0:
                dp[i][j] = max(- grid[i][j] + max(dp_normal[i + 1][j], dp_normal[i][j + 1]),
                               grid[i][j] + max(dp[i + 1][j], dp[i][j + 1]))
            else:
                dp[i][j] = grid[i][j] + max(dp[i + 1][j], dp[i][j + 1])

print(dp[0][0])
