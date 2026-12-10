R, C = map(int, input().split())
heights = []
for _ in range(R):
    heights.append(list(map(int, input().split())))
# 二维->一维 + 按高度排序
cells = []
for i in range(R):
    for j in range(C):
        cells.append((heights[i][j], i, j))
cells.sort(key=lambda x: x[0])

DIRS = ((-1, 0), (1, 0), (0, -1), (0, 1))
dp = [[1] * C for _ in range(R)]
for h, i, j in cells:
    for di, dj in DIRS:
        ni, nj = i + di, j + dj
        if 0 <= ni < R and 0 <= nj < C and heights[ni][nj] < heights[i][j]:
            dp[i][j] = max(dp[i][j], dp[ni][nj] + 1)

ans = max(max(row) for row in dp)
print(ans)
