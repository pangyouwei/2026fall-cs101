N, M = map(int, input().split())
nums = set(map(int, input().split()))

if len(nums) == N:
    print(N)
else:
    out = []
    for i in range(N):
        if i not in nums:
            out.append(i)
    print(*out)
