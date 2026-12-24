n = int(input())
ans = [[1] * (2 ** n) for _ in range(2 ** n)]


def dfs(i: int, j: int, count: int) -> None:
    if count == n:
        return

    for m in range(i, i + 2 ** (n - count - 1)):
        for k in range(j, j + 2 ** (n - count - 1)):
            ans[m][k] = 0
    dfs(i, j + 2 ** (n - count - 1), count + 1)
    dfs(i + 2 ** (n - count - 1), j, count + 1)
    dfs(i + 2 ** (n - count - 1), j + 2 ** (n - count - 1), count + 1)


dfs(i=0, j=0, count=0)
for _ in range(2 ** n):
    print(*ans[_])
