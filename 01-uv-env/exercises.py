"""课程 01 · uv 环境管理 练习

完成下面的 TODO，然后用 uv run 验证：
    uv run exercises.py

提示：可以打开一个新的 PowerShell 手动执行 uv 命令并观察输出，
再把结论填进函数里。
"""
from __future__ import annotations

import subprocess
import sys

# Windows 控制台默认 GBK，强制 UTF-8 避免中文/emoji 报错
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def exercise_1_uv_version() -> str:
    """TODO 1：用 subprocess 调用 `uv --version`，返回版本字符串。

    要求：用 subprocess.run 捕获输出，提取形如 "uv 0.11.24 ..." 的版本号。
    提示：在 Windows 上注意 encoding，可用 text=True, capture_output=True。
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return ""


def exercise_2_python_versions() -> list[str]:
    """TODO 2：调用 `uv python list --only-installed`，返回已托管 Python 版本列表。

    要求：每行去掉首尾空白，过滤掉空行，返回 list。
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return []


def exercise_3_create_venv_info() -> dict[str, str]:
    """TODO 3：解释 3 个 uv 命令的作用，填入字典（用一句话）。

    keys: "uv venv", "uv run", "uv sync"
    """
    return {
        "uv venv": "",  # TODO
        "uv run": "",  # TODO
        "uv sync": "",  # TODO
    }


def main() -> None:
    print("== 练习 1：uv 版本 ==")
    v = exercise_1_uv_version()
    print(v if v else "(未完成)")
    assert v, "请完成 TODO 1"

    print("\n== 练习 2：已托管的 Python ==")
    versions = exercise_2_python_versions()
    for line in versions:
        print("  ", line)
    assert versions, "请完成 TODO 2"

    print("\n== 练习 3：命令含义 ==")
    info = exercise_3_create_venv_info()
    for k, val in info.items():
        print(f"  {k:<10}: {val}")
    assert all(info.values()), "请完成 TODO 3"

    print("\n🎉 全部练习完成！")


if __name__ == "__main__":
    main()
