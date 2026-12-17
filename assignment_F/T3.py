from collections import deque


def bfs(graph, start, target):
    visited = [[False] * N for _ in range(M)]
    visited[start[0]][start[1]] = True
    dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    step = 0
    q = deque([start])
    while q:
        for _ in range(len(q)):
            x, y = q.popleft()
            if (x, y) == target:
                return step
            for dx, dy in dirs:
                nx, ny = x + dx, y + dy
                if 0 <= nx < M and 0 <= ny < N:
                    if not visited[nx][ny] and mat[nx][ny] != '#':
                        visited[nx][ny] = True
                        q.append((nx, ny))
        step += 1
    return -1


while True:
    M, N = map(int, input().split())
    if M == 0 and N == 0:
        break

    mat = []
    for _ in range(M):
        mat.append(list(input()))
    start = target = (0, 0)
    for i in range(M):
        for j in range(N):
            if mat[i][j] == '@':
                start = (i, j)
                break
    for i in range(M):
        for j in range(N):
            if mat[i][j] == '*':
                target = (i, j)
                break

    print(bfs(mat, start, target))
