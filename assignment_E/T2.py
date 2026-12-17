n = int(input())
rule = list(map(int, input().split()))

if sorted(rule) != list(range(1, n + 1)):
    print("NO")
else:
    stack = []
    out = []
    k = 0
    for i in range(1, n + 1):
        while stack and stack[-1] == rule[k]:
            j = stack.pop()
            out.append(f"POP {j}")
            k += 1
        stack.append(i)
        out.append(f"PUSH {i}")
        if stack[-1] == rule[k]:
            j = stack.pop()
            out.append(f"POP {j}")
            k += 1
    while stack and stack[-1] == rule[k]:
        j = stack.pop()
        out.append(f"POP {j}")
        k += 1
    if k == n:
        print("\n".join(out))
    else:
        print("NO")
