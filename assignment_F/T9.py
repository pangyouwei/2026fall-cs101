import heapq


def dijsktra(n: int, start: int, target: int):
    INF = float('inf')
    dist = [INF] * n
    dist[start] = 0
    parent = [-1] * n
    pq = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if dist[u] < d:
            continue
        if u == target:
            break
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[memo[v]]:
                dist[memo[v]] = nd
                parent[memo[v]] = u
                heapq.heappush(pq, (nd, memo[v]))
    path = []
    cur = target
    while cur != -1:
        if parent[cur] != -1:
            path.append((cur, dist[cur] - dist[parent[cur]]))
        else:
            path.append((cur, 0))
        cur = parent[cur]
    path.reverse()
    return dist, path


P = int(input())
memo = {}
for _ in range(P):
    memo[input()] = _
inv_memo = {v: k for k, v in memo.items()}
Q = int(input())
graph = [[] for _ in range(P)]
for _ in range(Q):
    a, b, d_str = input().split()
    d = int(d_str)
    graph[memo[a]].append((b, d))
    graph[memo[b]].append((a, d))
R = int(input())
for _ in range(R):
    ini, last = input().split()
    start, target = memo[ini], memo[last]
    dist, path = dijsktra(P, start, target)
    for i, (idx, distance) in enumerate(path):
        if len(path) == 1:
            print(inv_memo[idx])
        else:
            if i == 0:
                print(inv_memo[idx], '->', sep='', end='')
            elif i == len(path) - 1:
                print('(', str(distance), ')->', inv_memo[idx], sep='')
            else:
                print('(', str(distance), ')->', inv_memo[idx], '->', sep='', end='')
