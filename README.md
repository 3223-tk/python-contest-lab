# python-contest-lab

> Python 进阶训练营：**语言内功 · 正则专题 · 竞赛实战**
>
> 承接 [python-data-structures3223](https://github.com/3223-tk/python-data-structures3223)，
> 从「会用数据结构」走到「写得快、写得对、能上考场」。

## 这个仓库解决什么

| 真实的坑 | 对应练习 |
| --- | --- |
| 输出差一个空格就 WA，明明算法是对的 | `01-python-core/p01_string_format.py` |
| `sqrt(40)**2 == 40.00000000000001` 这种浮点暗坑 | `01-python-core/p03_gotchas.py` |
| 读输入、清洗字符串全靠 `split()` 硬凑 | `02-regex/` 整个模块 |
| 会写暴力，但不会二分答案 / DP 建模 | `03-algorithms/` |
| 考场模板每次现场重写 | `04-contest/templates.py` |

## 怎么用（3 步）

1. 打开一个练习文件，读开头 docstring 里的题面
2. **只实现 `solve()`**，别改函数签名、别改 `SAMPLES`
3. 跑自测：

```bash
python tools/check.py                 # 跑全部
python tools/check.py 02-regex        # 只跑正则模块
python tools/check.py 02-regex/r01_basics.py   # 只跑一题
```

输出长这样：`[PASS] 通过` / `[FAIL] 结果不对(附期望与实际)` / `[TODO] 还没写`。
练习文件里 `solve()` 全是 `TODO` —— 答案是自己写出来的，卡住了先写思路注释，再要提示。

## 规矩

- **零第三方依赖**，只用标准库。竞赛 / CSP 考场没有 `pip install` 这回事。
- 每个练习都要在注释里写清**时间/空间复杂度**，考场上复杂度判断比调对代码更值钱。
- 正则只用来做**输入清洗和格式校验**，不要用它写算法主逻辑（见 `docs/regex-cheatsheet.md` 最后一节）。
- 提交到 OJ 前，把 `solve()` 包一层 `stdin → stdout`，`04-contest/csp_mock_01.py` 是完整示范。

## 目录

```
docs/              路线图 · 正则速查表 · 竞赛笔记（这三条是"资料"，直接读）
01-python-core/    语言内功：格式化 / 生成器 / 暗坑 / 标准库
02-regex/          正则专题：基础 → 分组断言 → re API → 竞赛输入解析
03-algorithms/     竞赛算法：二分答案 / DP / 图与并查集
04-contest/        实战：可直接抄的模板 + CSP 风格模拟题
tools/check.py     一键自测
```

## 进度打卡

| 阶段 | 内容 | 状态 |
| --- | --- | --- |
| 01 | Python 语言内功（4 题） | ⬜ |
| 02 | 正则专题（4 题 + 速查表） | ⬜ |
| 03 | 竞赛算法（3 题） | ⬜ |
| 04 | CSP 实战与模板 | ⬜ |

> 建议配合 `docs/roadmap.md`：一条 6 周长期线，一条 12 天 CSP 冲刺线，按当天的精力选一条走。
