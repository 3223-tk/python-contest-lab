"""A01 · 二分答案：切木条

【题面】
有若干根木条，长度存在 wood 里。要切出至少 m 段**等长**的小段，
每段长度 L 必须是正整数；只能从单根木条上切，不能把余料拼接。
求能满足条件的最大 L；若怎么都切不出 m 段，返回 0。

    wood = [4, 7, 2], m = 5  ->  2
    （L=3 时 4//3 + 7//3 + 2//3 = 1+2+0 = 3 段，不够；
      L=2 时 2+3+1 = 6 段，够）

【要求】
  1. 用**二分答案**，不许从小到大枚举 L
  2. 复杂度 O(n log max(wood))，其中 n = len(wood)
  3. 在注释里写清：可行性函数 feasible(L) 为什么是单调的

【为什么练这个】
「求最大的最小值 / 最小的最大值」+ 可行性随答案单调 → 二分答案。
这是 CSP / 蓝桥 / LeetCode 里最高频的建模套路之一，比二分查找本身更常考。
关键不是会写 while，是能认出 check 函数的单调性。

【提示】
lo, hi = 1, max(wood)（hi 取上界，答案一定落在里面）
feasible(L) = sum(x // L for x in wood) >= m，用生成器省内存
模板：while lo < hi: mid = (lo + hi + 1) // 2 ... 注意 +1 防死循环
边界：wood 为空、m <= 0 时返回 0

【复杂度】O(n log M) 时间 / O(1) 额外空间，M = max(wood)
"""

SAMPLES = [
    (([4, 7, 2], 5), 2),
    (([4, 7, 2], 4), 2),
    (([10, 10], 2), 10),
    (([1, 1, 1], 5), 0),
    (([5], 1), 5),
    (([], 3), 0),
    (([8, 8], 3), 4),
]


def feasible(wood, length, m):
    """长度为 length 时能否切出至少 m 段。"""
    # TODO: 一行生成器求和，注意单调性（length 越大，段数只减不增）
    raise NotImplementedError("A01 feasible 还没写")


def solve(wood, m):
    # TODO: 在 [1, max(wood)] 上二分找最大的可行 length
    raise NotImplementedError("A01 还没写")
