s = list(input())
n = len(s)

dp_1 = [0] * (n + 1)
dp_2 = [0] * (n + 1)
for i in range(1, n + 1):
    if s[i - 1] == 'R':
        dp_1[i] = dp_1[i - 1]
        dp_2[i] = min(dp_1[i] + 1, dp_2[i - 1] + 1)
    elif s[i - 1] == 'B':
        dp_2[i] = dp_2[i - 1]
        dp_1[i] = min(dp_2[i] + 1, dp_1[i - 1]+ 1)

print(dp_1[-1])
