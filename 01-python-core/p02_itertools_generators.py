"""P02 · 生成器与 itertools：滑动窗口和

【题面】
给定整数列表 nums 和窗口大小 k，返回所有长度为 k 的连续窗口之和，
按窗口左端点从左到右排列。若 len(nums) < k 或 k <= 0，返回空列表。

    nums = [1, 2, 3, 4, 5], k = 3  ->  [9, 12, 15]

【要求】
  1. 用 `yield` 写一个生成器逐个产出窗口和（别一次性 append 完）
  2. 用 `itertools.accumulate` 做前缀和，把复杂度压到 O(n)
  3. solve() 里把生成器用 list() 收集后返回
  4. 不许写二重循环

【为什么练这个】
O(nk) 的暴力在 n = 1e5、k = 5e4 时直接 TLE。
前缀和 / 滑动窗口是竞赛最高频的「降复杂度」手段之一，
而生成器让你在数据流式到达时也能用同一套逻辑。

【提示】
带初值的前缀和：list(accumulate(nums, initial=0)) 长度是 n+1，
第 i 个窗口和 = pre[i+k] - pre[i]。

【复杂度】要求 O(n) 时间 / O(n) 空间（含前缀和）；生成器本身 O(1) 额外空间
"""

SAMPLES = [
    (([1, 2, 3, 4, 5], 3), [9, 12, 15]),
    (([1, 2], 3), []),
    (([5], 1), [5]),
    (([], 2), []),
    (([1, 2, 3], 0), []),
    (([-1, 2, -3, 4], 2), [1, -1, 1]),
]


def window_sums(nums, k):
    """生成器：逐个 yield 长度为 k 的窗口和。"""
    # TODO: 用 accumulate 做前缀和，然后 yield 每个窗口和
    raise NotImplementedError("P02 生成器还没写")
    yield  # 占位，写完后删掉（保留 yield 才能让它是生成器函数）


def solve(nums, k):
    # TODO: return list(window_sums(nums, k))，并处理 k <= 0 的边界
    raise NotImplementedError("P02 还没写")
