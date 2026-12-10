class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        # 其中存的是父节点，但不一定是根节点
        self.count = n

    def find(self, x):
        root = x
        while root != self.parent[root]:
            root = self.parent[root]
        while self.parent[x] != x:
            nxt = self.parent[x]
            self.parent[x] = root
            x = nxt
        return root

    def union(self, a, b):
        a = self.find(a)
        b = self.find(b)
        if a == b:
            return False
        self.parent[b] = a
        self.count -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)


while True:
    try:
        n, m = map(int, input().split())
        dsu = DSU(n)
        for _ in range(m):
            x, y = map(int, input().split())
            x -= 1
            y -= 1
            if dsu.connected(x, y):
                print("Yes")
            else:
                dsu.union(x, y)
                print("No")
        print(dsu.count)
        ans = {dsu.find(i) for i in range(n)}
        out = [str(s + 1) for s in sorted(ans)]
        print(' '.join(out))
    except EOFError:
        break
