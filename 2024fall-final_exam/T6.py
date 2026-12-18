from collections import deque

n = int(input())
mat = []
for _ in range(n):
    mat.append(list(map(int, input().split())))

INF = float('inf')
q = deque([(0, 0, 0)])  # (尾r, 尾c, state)
dist = [[[INF] * 2 for _ in range(n)] for _ in range(n)]  # dist[r][c][state]=min_step
dist[0][0][0] = 0
while q:
    # state=0 水平；state=1 竖直
    r, c, state = q.popleft()
    if state == 0:
        if c + 2 < n and mat[r][c + 2] != 1:
            if dist[r][c + 1][0] == INF:
                dist[r][c + 1][0] = dist[r][c][0] + 1
                q.append((r, c + 1, 0))
        if r + 1 < n and mat[r + 1][c] != 1 and mat[r + 1][c + 1] != 1:
            if dist[r + 1][c][0] == INF:
                dist[r + 1][c][0] = dist[r][c][0] + 1
                q.append((r + 1, c, 0))
            if dist[r][c][1] == INF:
                dist[r][c][1] = dist[r][c][0] + 1
                q.append((r, c, 1))
    elif state == 1:
        if r + 2 < n and mat[r + 2][c] != 1:
            if dist[r + 2][c][1] == INF:
                dist[r + 1][c][1] = dist[r][c][1] + 1
                q.append((r + 1, c, 1))
        if c + 1 < n and mat[r][c + 1] != 1 and mat[r + 1][c + 1] != 1:
            if dist[r][c + 1][1] == INF:
                dist[r][c + 1][1] = dist[r][c][1] + 1
                q.append((r, c + 1, 1))
            if dist[r][c][0] == INF:
                dist[r][c][0] = dist[r][c][1] + 1
                q.append((r, c, 0))

ans = dist[n - 1][n - 2][0] if dist[n - 1][n - 2][0] != INF else -1
print(ans)
