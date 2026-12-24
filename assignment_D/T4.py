n = int(input())
for _ in range(n):
    lst = list(map(int, input().split()))
    m = lst[0]
    nums = lst[1:]

    # 二维！！！
    dp = [[0] * m for _ in range(m)]
    for i in range(m):
        dp[i][i] = nums[i]
    for i in range(m - 1, -1, -1):
        for j in range(i + 1, m):
            dp[i][j] = max(nums[i] - dp[i + 1][j], nums[j] - dp[i][j - 1])

    if dp[0][-1] >= 0:
        print("true")
    else:
        print("false")
