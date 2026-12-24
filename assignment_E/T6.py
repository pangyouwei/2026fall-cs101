import heapq

INF = float('inf')
max_w = 0
N, P, K = map(int, input().split())
adj = [[] for _ in range(N + 1)]  # 邻接表
for _ in range(P):
    A, B, L = map(int, input().split())
    adj[A].append((B, L))
    adj[B].append((A, L))
    max_w = max(max_w, L)


def feasible(mid):
    dist = [INF] * (N + 1)
    dist[1] = 0
    pq = [(0, 1)]
    while pq:
        d, u = heapq.heappop(pq)
        if dist[u] < d:
            continue
        for v, w in adj[u]:
            cost = 1 if w > mid else 0
            nd = d + cost
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist[N] <= K


if not feasible(max_w):
    print(-1)
else:
    lo, hi = 0, max_w
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(mid):
            hi = mid
        else:
            lo = mid + 1
    print(lo)
