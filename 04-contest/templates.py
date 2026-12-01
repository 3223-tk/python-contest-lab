"""考场模板集（已写完整，直接抄）

只依赖标准库，和 CSP / 蓝桥 / VJudge 的 Python 环境一致。
每块都附了「什么时候用」和复杂度，别只会复制。

用法：
    from templates import read_tokens, write_lines, DSU, dijkstra
    from templates import binary_search_answer, bfs, INF, setup
"""

from __future__ import annotations

import heapq
import sys
from collections import deque

INF = 10 ** 18


def setup() -> None:
    """递归 DFS / 树形 DP 前调一次，默认递归上限 1000 不够用。"""
    sys.setrecursionlimit(1 << 20)


def read_tokens():
    """一次性读完全部 token，返回 list[bytes]。

    int(b'123') 可以直接转，不必 decode。
    什么时候用：输入是纯数字/单词、n >= 1e5 行，或不在乎按行结构时。
    什么时候不用：每行格式不规则（改用 sys.stdin 逐行 + 正则，见 02-regex/r04）。
    """
    return sys.stdin.buffer.read().split()


def write_lines(lines) -> None:
    """一次写完所有输出，别在循环里 print —— IO 次数才是瓶颈。"""
    sys.stdout.write("\n".join(map(str, lines)))


class DSU:
    """并查集：路径压缩 + 按 size 合并。

    用于：判环、连通分量、最小生成树、离线合并类问题。
    复杂度：单次操作 O(alpha(n))，近似 O(1)。
    """

    __slots__ = ("parent", "size", "count")

    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n
        self.count = n  # 当前连通分量数

    def find(self, x: int) -> int:
        """迭代版路径压缩，避免深链递归爆栈。"""
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != x:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a: int, b: int) -> bool:
        """成功合并返回 True；本来就连着返回 False。"""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.count -= 1
        return True

    def connected(self, a: int, b: int) -> bool:
        return self.find(a) == self.find(b)

    @property
    def components(self) -> int:
        return self.count


def dijkstra(n: int, adj, src: int, inf: int = INF):
    """单源最短路（非负权）。

    adj[v] = [(to, weight), ...]，节点编号 0 ~ n-1。
    返回 dist 列表，不可达为 inf。
    复杂度 O((n + m) log n)，m 为边数。负权不能用，要换 Bellman-Ford / SPFA。
    """
    dist = [inf] * n
    dist[src] = 0
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist


def binary_search_answer(lo: int, hi: int, feasible):
    """二分答案骨架：找最大的满足 feasible(x) 的 x。

    前提：feasible 单调 —— 小 x 为 True、大 x 为 False（或反过来，相应调整）。
    注意 mid 的 +1：否则 lo 和 hi 相邻时会死循环。
    复杂度 O(log(hi - lo) * feasible 的代价)。
    """
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if feasible(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


def bfs(n: int, adj, src: int):
    """无权图最短路 / 层序遍历。adj[v] = [to, ...]。复杂度 O(n + m)。"""
    dist = [-1] * n
    dist[src] = 0
    q = deque([src])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


if __name__ == "__main__":
    # 模板自检：直接 `python templates.py` 应该没有任何输出
    d = DSU(5)
    assert d.union(0, 1) and d.union(1, 2) and d.union(3, 4)
    assert not d.union(0, 2)
    assert d.components == 2 and d.connected(0, 2) and not d.connected(0, 3)
    adj = [[(1, 2), (2, 5)], [(2, 1)], []]
    assert dijkstra(3, adj, 0) == [0, 2, 3]
    assert binary_search_answer(1, 100, lambda x: x * x <= 400) == 20
    assert bfs(3, [[1, 2], [2], []], 0) == [0, 1, 1]
    print("templates.py self-check: OK")
