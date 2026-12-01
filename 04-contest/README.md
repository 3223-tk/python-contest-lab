# 04 · 竞赛实战与考场模板

前三个模块练「怎么写对」，这个模块练「怎么带进考场」。

| 文件 | 性质 | 说明 |
| --- | --- | --- |
| `templates.py` | **可直接抄的模板（已写完整）** | 快读 / 并查集 / Dijkstra / 二分答案 / BFS |
| `csp_mock_01.py` | **练习（TODO）** | CSP 风格模拟题，附 `stdin → stdout` 的完整包装示范 |

## `templates.py` 怎么用

它不是练习，是给你在考场上直接复制的。但**别只会复制**：
按 `docs/roadmap.md` 的 D12，考前要能不查资料手写一遍。

```python
from templates import read_tokens, DSU, dijkstra, binary_search_answer

data = read_tokens()          # list[bytes]，int(b'123') 可直接转 int
d = DSU(n); d.union(0, 1)    # d.components 是连通分量数
dist = dijkstra(n, adj, 0)   # adj[v] = [(to, weight), ...]
```

模板全部只用标准库，符合考场环境。

## 练习函数 → OJ 提交代码

`csp_mock_01.py` 里 `solve()` 保持纯函数，`main()` 负责 IO：

```python
def main():
    data = sys.stdin.buffer.read().split()
    ...
    sys.stdout.write(str(solve(intervals)))
```

**为什么必须分开**：纯函数才能被 `tools/check.py` 自动跑样例，
也才能在本地用 `in.txt` 对拍。一边读 stdin 一边算的代码没法自动测。

提交到 VJudge / OJ 时，把 `solve` + `main` + `import` 一起贴过去即可。
本地验证：

```bash
python 04-contest/csp_mock_01.py < in.txt
```

## 考场 60 秒自查

见 `docs/contest-notes.md` §5。最常丢分的还是那两条：
**输出格式逐字符一致**、**复杂度对得上数据范围**。

## 附加

- 给 `csp_mock_01.py` 加一个 `in.txt`，造 5 组边界数据（空、n=1、全重叠、大数、负数）
- 改成「输出最多能选的区间本身」而不只是数量，想想贪心还成不成立
- 用 `templates.py` 的 `binary_search_answer` 重写 `03-algorithms/a01_binary_search.py`，对比一下
