def signal(x: int) -> int:
    if x > 0:
        return 1
    elif x < 0:
        return -1
    else:
        return 0


n = int(input())
nums = list(map(int, input().split()))

ans = n
pre = -signal(nums[1] - nums[0])
for i in range(1, n):
    cur = signal(nums[i] - nums[i - 1])
    if cur == 0 or cur * pre == 1:
        ans -= 1
    if cur != 0:
        pre = signal(nums[i] - nums[i - 1])

print(ans)
