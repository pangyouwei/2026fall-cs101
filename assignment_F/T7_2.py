import sys
from functools import lru_cache

sys.setrecursionlimit(2500)


def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    it = iter(input_data)
    t = int(next(it))
    for _ in range(t):
        N = int(next(it))
        ini_x = int(next(it))
        ini_y = int(next(it))
        MaxVal = int(next(it))
        platforms = []
        for _ in range(N):
            x1 = int(next(it))
            x2 = int(next(it))
            h = int(next(it))
            platforms.append((x1, x2, h))
        platforms.sort(key=lambda p: -p[2])

        @lru_cache(None)
        def dfs(x, y, parent_idx):
            """返回从(x, y)位置到地面的最小水平运动时间
            （到达(x, y)位置前Jimmy在第parent_idx个平台）"""
            for i in range(parent_idx + 1, N):
                px1, px2, ph = platforms[i]
                if y - ph > MaxVal:
                    return float('inf')
                if px1 <= x <= px2:
                    go_left = (x - px1) + dfs(px1, ph, i)
                    go_right = (px2 - x) + dfs(px2, ph, i)
                    # 只找第一个能接住Jimmy的平台！
                    return min(go_left, go_right)
            if y <= MaxVal:
                return 0
            else:
                return float('inf')

        min_horizontal_dist = dfs(ini_x, ini_y, -1)
        print(ini_y + min_horizontal_dist)


if __name__ == '__main__':
    solve()
