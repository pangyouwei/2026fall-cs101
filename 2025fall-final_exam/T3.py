nums = list(map(int, input().split()))
n = len(nums)


def dfs(i: int) -> int:
    if i == n - 1:
        return 0

    used = set()
    cur = 0
    for j in range(i + 1, n):
        if nums[j] >= nums[i] and nums[j] not in used:
            used.add(nums[j])
            cur += dfs(j) + 1
    return cur


ans = 0
used_start = set()
for i in range(n):
    if nums[i] not in used_start:
        used_start.add(nums[i])
        ans += dfs(i)
print(ans)
