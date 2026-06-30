"""课程 01 · uv 环境管理 示例代码

运行方式（确保在 01-uv-env 目录下）：
    uv run demo.py

本脚本演示用 Python 代码读取/展示 uv 管理的环境信息，
帮助理解 uv 托管了哪些东西。
"""
from __future__ import annotations

import os
import platform
import sys
from pathlib import Path

# Windows 控制台默认 GBK，遇到 emoji/中文会 UnicodeEncodeError
# 强制 stdout/stderr 用 UTF-8，是跨平台脚本的标准做法
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def show_runtime() -> None:
    print("== Python 运行时信息 ==")
    print(f"解释器路径 : {sys.executable}")
    print(f"版本       : {platform.python_version()}")
    print(f"实现       : {platform.python_implementation()}")
    print(f"平台       : {platform.platform()}")
    # uv 托管的 Python 通常位于 %APPDATA%\uv\python\... 下
    if "uv" in sys.executable.lower() or "uv" in os.environ.get("PATH", "").lower():
        print("提示       : 当前 Python 由 uv 托管")


def show_venv() -> None:
    print("\n== 虚拟环境信息 ==")
    venv = os.environ.get("VIRTUAL_ENV")
    print(f"VIRTUAL_ENV 环境变量 : {venv or '(未激活，可能由 uv run 自动使用)'}")
    prefix = Path(sys.prefix)
    print(f"sys.prefix           : {prefix}")
    print(f"是否在虚拟环境中     : {prefix.name == '.venv' or bool(venv)}")


def show_path_layout() -> None:
    print("\n== sys.path 前 3 项（解释器去哪找模块）==")
    for p in sys.path[:3]:
        print(f"  - {p}")


def show_env_hints() -> None:
    print("\n== 常用 uv 命令速查 ==")
    cmds = [
        ("uv python list", "列出可用 Python 版本"),
        ("uv python install 3.12", "安装 Python 3.12"),
        ("uv venv", "创建 .venv 虚拟环境"),
        ("uv run demo.py", "在项目环境中运行脚本"),
        ("uv init", "初始化项目 (生成 pyproject.toml)"),
        ("uv add requests", "添加并安装依赖"),
        ("uv sync", "按 uv.lock 同步依赖"),
        ("uv lock", "重新锁定依赖"),
        ("uv tree", "查看依赖树"),
        ("uv tool install ruff", "全局安装 CLI 工具"),
        ("uvx ruff check .", "临时运行工具 (uv tool run 的别名)"),
    ]
    for cmd, desc in cmds:
        print(f"  {cmd:<32} # {desc}")


def main() -> None:
    show_runtime()
    show_venv()
    show_path_layout()
    show_env_hints()
    print("\n✅ demo 运行完成。接下来请打开 exercises.py 完成练习。")


if __name__ == "__main__":
    main()
