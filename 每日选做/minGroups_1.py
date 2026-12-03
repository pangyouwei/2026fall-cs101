import heapq


class Solution:
    def minGroups(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x: x[0])
        heap = []

        for l, r in intervals:
            if heap and heap[0] < l:  # 总取heap[0]，这是一步贪心
                heapq.heapreplace(heap, r)  # 无重叠，len(heap)保持不变
            else:
                heapq.heappush(heap, r)  # 有重叠，len(heap) + 1

        return len(heap)
        # 最小分组数 = 某一时刻的最大重叠数
