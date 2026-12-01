"""A03 · 图：并查集求连通分量数

【题面】
有 n 个节点，编号 0 ~ n-1，给定无向边列表 edges = [(u, v), ...]。
返回图的**连通分量个数**。自环和重边都要能正确处理。

    n = 5, edges = [(0,1), (1,2), (3,4)]  ->  2
    （{0,1,2} 一组，{3,4} 一组）

【要求】
  1. 用并查集：路径压缩 + 按秩（或按 size）合并
  2. 不要用 BFS/DFS 作为主解法（BFS 版本写在注释里当对照）
  3. 复杂度 O((n + m) * α(n))，α 是反阿克曼函数，近似常数

【为什么练这个】
并查集是「动态连通性」的标准工具：判环、最小生成树、离线查询、社交网络分组都靠它。
路径压缩那三行代码看起来简单，但「为什么 find 要边查边改父指针」
和「为什么要按秩合并」得能讲清楚，否则换个题就写不出来。

【提示】
parent = list(range(n)); size = [1] * n
find(x) 递归或迭代 + 路径压缩
union(a, b) 先找根，根相同直接返回 False；否则小树挂大树
答案 = len({find(i) for i in range(n)})，也可以在 union 时递减计数

【边界】n = 0、edges 为空、自环 (u == u)、重边、节点编号越界（可假设输入合法）

【复杂度】O((n + m) α(n)) 时间 / O(n) 空间
"""

SAMPLES = [
    ((5, [(0, 1), (1, 2), (3, 4)]), 2),
    ((4, []), 4),
    ((3, [(0, 1), (1, 2), (0, 2)]), 1),
    ((1, []), 1),
    ((4, [(0, 0), (1, 1), (2, 3)]), 3),
    ((6, [(0, 1), (2, 3), (4, 5), (0, 2), (2, 4)]), 1),
]


class DSU:
    """并查集。可以直接抄进 04-contest/templates.py 的版本对照。"""

    def __init__(self, n):
        # TODO: 初始化 parent / size / 分量计数
        raise NotImplementedError("A03 DSU.__init__ 还没写")

    def find(self, x):
        # TODO: 路径压缩
        raise NotImplementedError("A03 DSU.find 还没写")

    def union(self, a, b):
        # TODO: 按 size 合并，根相同返回 False，成功合并返回 True
        raise NotImplementedError("A03 DSU.union 还没写")


def solve(n, edges):
    # TODO: 建 DSU，逐条 union，返回连通分量数
    raise NotImplementedError("A03 还没写")
