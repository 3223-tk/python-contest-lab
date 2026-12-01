# 竞赛实战笔记（Python）

> 这份是「上考场前最后看一眼」的清单。下面每条都对应一个真实的 WA / TLE 原因。

---

## 1. 输入输出模板

```python
import sys

def main():
    data = sys.stdin.buffer.read().split()   # 一次性读完全部 token，最快
    it = iter(data)
    n = int(next(it))
    ...
    sys.stdout.write('\n'.join(ans))        # 别在循环里 print

main()
```

- 每行结构固定时用 `sys.stdin.readline`，需要按行处理时才用 `for line in sys.stdin`。
- `input()` 在 1e5 行以上会明显变慢；`sys.stdin.buffer.read()` 是 Python 里最快的读法。
- 输出用 `'\n'.join(...)` 一次写，**不要在循环里 print**（IO 次数才是瓶颈）。
- 字节 token 可以直接 `int(b'123')`，不用先 decode。

---

## 2. 数据范围 → 算法选择（背下来）

| n 的量级 | 允许的复杂度 | 典型做法 |
| --- | --- | --- |
| n ≤ 20 | O(2^n) | 状压 / 爆搜 / 枚举子集 |
| n ≤ 100 | O(n³) | Floyd / 区间 DP |
| n ≤ 1e3 | O(n²) | 双循环 DP / 朴素最短路 |
| n ≤ 1e5 | O(n log n) | 排序 / 堆 / 并查集 / 二分 / 线段树 |
| n ≤ 1e6 | O(n) | 前缀和 / 双指针 / 单调栈 / 哈希表 |
| n ≥ 1e7 | O(log n) / 数学 | 公式 / 快速幂 / 预处理 |

看到 `n ≤ 1e5` 却写了两层循环，先别调 bug，先换算法。

---

## 3. 常见 WA 清单

- **输出格式逐字符一致**：逗号后有没有空格、保留几位小数、末尾多一个空格、多行之间要不要空行。
  平台常按字符串全等判分，肉眼看着一样不代表一样。自查用 `repr(got) == repr(want)`。
- **浮点误差**：`sqrt(40)**2 == 40.00000000000001`。
  能全程用整数就别开根号（比较边长平方）；必须比较时用 `abs(a-b) <= 1e-9 * max(1, abs(a), abs(b))` 这类**相对容差**，别写死 `1e-9`。
- **整数除法**：`/` 得 float，要整除用 `//`；负数整除 Python 是向下取整，和 C++ 不同。
- **递归深度**：默认 1000，树/DFS 深了要 `sys.setrecursionlimit(10**6)`。
- **可变默认参数**：`def f(x, acc=[])` 会在多次调用间共享同一个列表，改成 `acc=None`。
- **浅拷贝**：`b = a * 3` 对嵌套列表是共享引用，二维要用列表推导或 `deepcopy`。
- **边界**：空输入、n=1、全相同、最大值、负数。写完先自己造这 5 类用例。
- **多组数据没重置**：全局变量 / 并查集 / visited 每组都要重建。

---

## 4. 常用工具速记

| 需求 | 用什么 |
| --- | --- |
| 有序插入位置 / 离散化 | `bisect.bisect_left` / `bisect_right` |
| 计数 / 频次 | `collections.Counter` |
| 队列 / 双端 | `collections.deque`（别用 `list.pop(0)`，O(n)） |
| 堆 / 第 k 大 | `heapq`（只有小根堆，取负数模拟大根） |
| 前缀和 / 累加 | `itertools.accumulate` |
| 排列组合 | `itertools.product` / `combinations` / `permutations` |
| 默认字典 | `collections.defaultdict(list)` |
| LRU / 记忆化 | `functools.lru_cache` |

---

## 5. 提交前 60 秒自查

1. 复杂度对得上数据范围吗？
2. 输出格式和样例 `repr` 比过吗？
3. 有没有留在循环里的 `print` / `re.compile`？
4. 空输入和 n=1 跑过吗？
5. `solve()` 里有没有调试用的 `print` 忘了删？

---

## 6. 本地自测流程

```bash
python tools/check.py                    # 跑全部样例
python tools/check.py 02-regex           # 只跑某个模块
python 04-contest/csp_mock_01.py < in.txt   # 用文件喂 stdin，贴近 OJ
```

`solve()` 保持纯函数（不读 stdin、不 print），自测和 OJ 提交才能共用一套代码，
包装方式见 `04-contest/csp_mock_01.py` 的 `main()`。

---

## 我踩过的坑

> 这一节留给自己填。每踩一次就补一行，写清楚「现象 / 原因 / 以后怎么防」，
> 比多刷三道题有用。

| 日期 | 现象 | 原因 | 以后怎么防 |
| --- | --- | --- | --- |
|  |  |  |  |
