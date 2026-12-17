n = int(input())
lst = []
for i in range(1, n + 1):
    a, b, c = map(int, input().split())
    t = a + b + c
    lst.append((-t, -a, i))

lst.sort()

for _ in range(5):
    print(lst[_][2], -lst[_][0])
