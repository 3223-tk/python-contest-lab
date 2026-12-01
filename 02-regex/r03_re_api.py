"""R03 · re API 实战：解析日志

【题面】
给定多行日志 text，合法行格式严格如下：
    [INFO] 2026-12-01 21:24:36 user=alice cost=12ms
提取所有**合法行**，返回 list[tuple[str, str, int]]：
    [(level, user, cost_ms), ...]，按出现顺序，cost 转成 int。

规则：
  - level 只接受 DEBUG / INFO / WARN / ERROR
  - user 由字母数字下划线组成，至少一个字符
  - cost 是正整数，单位固定为 ms
  - 日期时间格式固定 YYYY-MM-DD HH:MM:SS
  - 任何格式不符的行（缺字段、多空格、cost 非数字…）一律忽略
  - 允许行首行尾有空白

【要求】
  1. 用 re.compile 预编译一个带**命名组**的模式，提到模块级
  2. 用 finditer 或逐行 fullmatch 提取（二选一，在注释里说明为什么选它）
  3. 至少用一次 re.M 或显式 splitlines()；说清 $ 和 \\Z 的区别
  4. 不要写成一堆 if 'user=' in line 的手工切片

【为什么练这个】
match / search / fullmatch / findall / finditer / sub 这组 API 最容易混：
findall 有捕获组时只返回组内容，finditer 才给完整 Match 对象和位置。
真实场景（洗日志、对拍、解析 OJ 输出）里这一组天天用。

【提示】
命名组写法：(?P<level>DEBUG|INFO|WARN|ERROR)、(?P<user>\\w+)、(?P<cost>\\d+)。
用 re.M 时 ^ 和 $ 匹配每一行首尾，配合 [ \\t]* 吃掉行首尾空白。

【复杂度】O(len(text)) 时间 / O(匹配行数) 空间
"""

import re

SAMPLES = [
    (
        "\n".join([
            "[INFO] 2026-12-01 21:24:36 user=alice cost=12ms",
            "noise line",
            "[WARN] 2026-12-01 21:25:00 user=bob cost=3ms",
            "[ERROR] bad format cost=xx",
            "  [DEBUG] 2026-12-01 21:26:00 user=carol cost=105ms  ",
            "[TRACE] 2026-12-01 21:27:00 user=dave cost=1ms",
        ]),
        [("INFO", "alice", 12), ("WARN", "bob", 3), ("DEBUG", "carol", 105)],
    ),
    ("", []),
    ("[INFO] 2026-12-01 21:24:36 user=a cost=0ms", [("INFO", "a", 0)]),
]

LOG_LINE = re.compile(r"TODO: 在这里写带命名组的多行模式", re.M)


def solve(text):
    # TODO: 遍历匹配，取 group('level'/'user'/'cost')，组装成 list[tuple]
    raise NotImplementedError("R03 还没写")
