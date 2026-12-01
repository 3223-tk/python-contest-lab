"""CSP 风格模拟题 01 · 最多不重叠区间（练习 TODO）

【题面】
给定 n 个闭区间 [l, r]，从中选出尽可能多的区间，使任意两个都不重叠。
规定：若前一个区间的 r >= 后一个区间的 l，就算重叠（端点相接也算）。

    [(1, 3), (2, 4), (4, 6), (7, 9)]  ->  3
    选 (1,3)、(4,6)、(7,9)；注意 (2,4) 和 (4,6) 端点都是 4，不能同选。

【输入格式】（main() 读取）
    第一行 n
    接下来 n 行，每行两个整数 l r

【输出格式】
    一行一个整数，最多能选的区间数；末尾不加多余空格

【要求】
  1. 按**右端点升序**排序后贪心，O(n log n)
  2. 在注释里写清贪心的正确性（交换论证：为什么先选最早结束的不吃亏）
  3. solve() 保持纯函数，不读 stdin、不 print

【为什么练这个】
区间调度是贪心的入门题，也是 CSP 第二题的常见原型。
更重要的是这个文件的 **main() 包装示范**：练习函数怎么变成能直接交到 OJ 的代码。

【提示】
last_end 初始化成非常小的值（float('-inf') 或 -(10**18)）
遍历排序后的区间，若 l > last_end（严格大于，因为 r >= l 算重叠）就选它

【边界】空列表、n=1、区间完全相同、l/r 为负数、退化区间 l == r

【复杂度】O(n log n) 时间 / O(n) 空间（含排序）
"""

import sys

SAMPLES = [
    ([(1, 3), (2, 4), (4, 6), (7, 9)], 3),
    ([(1, 2), (2, 3), (3, 4)], 2),
    ([], 0),
    ([(1, 1)], 1),
    ([(1, 10), (2, 3), (4, 5), (6, 7)], 3),
    ([(1, 5), (1, 5), (1, 5)], 1),
    ([(-5, -1), (0, 3), (4, 8)], 3),
]


def solve(intervals):
    # TODO: 按右端点排序 + 贪心选择
    # 写完在上方注释里补交换论证
    raise NotImplementedError("CSP mock 01 还没写")


def main():
    """stdin -> solve() -> stdout 的标准包装，提交 OJ 时连这段一起贴。"""
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    intervals = [(int(next(it)), int(next(it))) for _ in range(n)]
    sys.stdout.write(str(solve(intervals)))


if __name__ == "__main__":
    main()
