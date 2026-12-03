class Solution:
    def minGroups(self, intervals: list[list[int]]) -> int:
        events = []
        for l, r in intervals:
            events.append((l, 1))
            events.append((r + 1, -1))  # +1以解决临界情况
        events.sort()

        cur = best = 0
        for _, delta in events:
            cur += delta
            best = max(best, cur)

        return best
