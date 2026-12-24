s = input()
stack = []

for ch in s:
    if stack and ch == stack[-1]:
        stack.pop()
    else:
        stack.append(ch)

ans = ''.join(stack) if stack else 'Empty'
print(ans)
