T = int(input())
DIRS = ((1, 2), (1, -2), (-1, 2), (-1, -2), (2, 1), (2, -1), (-2, 1), (-2, -1))


def dfs(a: int, b: int, cnt: int) -> int:
    if cnt == n * m:
        return 1

    visited[a][b] = True
    res = 0
    for da, db in DIRS:
        na, nb = a + da, b + db
        if 0 <= na < n and 0 <= nb < m and not visited[na][nb]:
            visited[na][nb] = True
            cnt += 1
            res += dfs(na, nb, cnt)
            cnt -= 1
            visited[na][nb] = False

    return res


for _ in range(T):
    n, m, x, y = map(int, input().split())
    visited = [[False] * m for _ in range(n)]
    ans = 0
    print(dfs(x, y, cnt=1))
