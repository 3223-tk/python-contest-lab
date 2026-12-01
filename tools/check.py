#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""一键自测：跑所有练习的样例，输出进度。

用法：
    python tools/check.py                          # 跑全部
    python tools/check.py 02-regex                 # 只跑正则模块
    python tools/check.py r01_basics               # 按文件名模糊匹配
    python tools/check.py 02-regex/r01_basics.py   # 指定单个文件

约定：
    每个练习文件定义 SAMPLES = [(args, expected), ...] 和 solve(...)
    args 是 tuple 时按位置展开成多个参数，否则作为单个参数传入
    solve() 抛 NotImplementedError 视为「还没写」，不算失败

退出码：有 FAIL / ERR 时返回 1，否则返回 0（TODO 不影响退出码）。
零第三方依赖，只用标准库。
"""

from __future__ import annotations

import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MODULES = ("01-python-core", "02-regex", "03-algorithms", "04-contest")

PASS, FAIL, TODO, ERR = "[PASS]", "[FAIL]", "[TODO]", "[ERR ]"


def discover(target=None):
    files = []
    for name in MODULES:
        folder = ROOT / name
        if folder.is_dir():
            files.extend(sorted(folder.glob("*.py")))
    if not target:
        return files
    t = target.replace("\\", "/").lstrip("./")
    return [p for p in files if t in p.relative_to(ROOT).as_posix() or t in p.stem]


def load_module(path):
    spec = importlib.util.spec_from_file_location("lab_" + path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def check_file(path):
    """返回 (状态, 明细 dict)；None 表示这不是练习文件。"""
    try:
        src = path.read_text(encoding="utf-8")
        if "SAMPLES" not in src:
            return None
        mod = load_module(path)
        samples = getattr(mod, "SAMPLES", None)
        solve = getattr(mod, "solve", None)
        if not isinstance(samples, (list, tuple)) or not callable(solve):
            return None

        total = len(samples)
        passed = 0
        failures = []
        todo = None
        error = None
        for args, expected in samples:
            try:
                got = solve(*args) if isinstance(args, tuple) else solve(args)
            except NotImplementedError as exc:
                todo = str(exc)
                break
            except Exception as exc:  # noqa: BLE001 - 自测工具需要兜住所有异常
                error = "%s: %s" % (type(exc).__name__, exc)
                break
            if got == expected:
                passed += 1
            else:
                failures.append((args, expected, got))
        return todo, error, failures, passed, total
    except Exception as exc:  # noqa: BLE001 - 单个文件出错不影响其他文件
        return None, "%s: %s" % (type(exc).__name__, exc), [], 0, 0


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, OSError):
        pass

    target = " ".join(sys.argv[1:]).strip() or None
    files = discover(target)
    if not files:
        print("没有匹配的练习文件：%s" % (target or "<全部>"))
        print("可用模块：%s" % ", ".join(MODULES))
        return 1

    stats = {PASS: 0, FAIL: 0, TODO: 0, ERR: 0}
    current_group = None
    for path in files:
        result = check_file(path)
        if result is None:
            continue
        group = path.parent.name
        if group != current_group:
            print("\n%s" % group)
            current_group = group
        todo, error, failures, passed, total = result
        name = path.name
        if error:
            stats[ERR] += 1
            print("  %s %-28s %s" % (ERR, name, error))
        elif todo:
            stats[TODO] += 1
            print("  %s %-28s 0/%d  %s" % (TODO, name, total, todo))
        elif failures:
            stats[FAIL] += 1
            print("  %s %-28s %d/%d 通过" % (FAIL, name, passed, total))
            for args, expected, got in failures[:3]:
                print("        期望 %r" % (expected,))
                print("        实际 %r" % (got,))
            if len(failures) > 3:
                print("        ... 另有 %d 个用例不符" % (len(failures) - 3))
        else:
            stats[PASS] += 1
            print("  %s %-28s %d/%d" % (PASS, name, passed, total))

    n = sum(stats.values())
    print("\n" + "-" * 52)
    print("共 %d 题 | 通过 %d | 未通过 %d | 待完成 %d | 异常 %d"
          % (n, stats[PASS], stats[FAIL], stats[TODO], stats[ERR]))
    if stats[TODO]:
        print("提示：打开一个练习文件，只实现 solve()，再跑一次本脚本。")
    if target is None and stats[PASS] == n and n:
        print("全部通过，可以往前推进 docs/roadmap.md 的下一条了。")
    return 1 if (stats[FAIL] or stats[ERR]) else 0


if __name__ == "__main__":
    sys.exit(main())
