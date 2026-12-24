import heapq

N = int(input())
a = list(map(int, input().split()))

low = []
high = []
out = []

for i, x in enumerate(a):
    heapq.heappush(low, -x)
    heapq.heappush(high, -heapq.heappop(low))
    if len(low) < len(high):
        heapq.heappush(low, -heapq.heappop(high))
    if i % 2 == 0:
        out.append(str(-low[0]))

print('\n'.join(out))
