"""P04 · 标准库提速：有序表查询

【题面】
给定升序整数列表 nums 和查询列表 queries。
对每个 q，返回 q 在 nums 中的**第一个 >= q 的下标**（即插入位置）；
若 q 大于所有元素，返回 len(nums)。返回与 queries 等长的 list[int]。

    nums = [1, 3, 5, 7], queries = [3, 4, 8, 0]  ->  [1, 2, 4, 0]

【要求】
  1. 用 bisect 模块，总复杂度 O(n + q log n)
  2. 不许 list.index、不许线性扫描、不许 for 循环暴力找位置
  3. nums 里可能有重复元素，插入位置取最左边那个

【为什么练这个】
查询一多，`q in nums` / `nums.index(q)` 就是 O(nq)。
bisect 还顺带解决离散化、LIS、二分答案这些高频场景 —— 是竞赛里性价比最高的标准库。

【附加】想清楚：怎么用 bisect_left / bisect_right 在 O(log n) 内求某个值出现了几次？

【复杂度】O(q log n) 时间 / O(q) 空间
"""

SAMPLES = [
    (([1, 3, 5, 7], [3, 4, 8, 0]), [1, 2, 4, 0]),
    (([], [1, 2]), [0, 0]),
    (([2, 2, 2], [2, 3, 1]), [0, 3, 0]),
    (([-5, 0, 10], [-10, 0, 10, 11]), [0, 1, 2, 3]),
]


def solve(nums, queries):
    # TODO: 用 bisect_left 逐查询求插入位置
    raise NotImplementedError("P04 还没写")
