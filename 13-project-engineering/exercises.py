"""课程 13 · 项目工程化 练习

完成下面的 4 个 TODO，然后用 uv run 验证：
    uv run exercises.py

每个函数都有 assert 自动校验答案，未完成时会给出友好提示且不会崩溃。
建议先自己写，写完再运行检查。只用标准库（tomllib / importlib.metadata 等）。

练习目标：
    1. 生成标准 src layout 项目骨架的目录树字符串
    2. 解析一段简化的 pyproject.toml，提取 [project].dependencies
    3. 实现一个 cli 入口函数（console_scripts 风格）
    4. 用 importlib.metadata 读取已安装包的 (version, summary)
"""
from __future__ import annotations

import io
import sys
from contextlib import redirect_stdout

# Windows 控制台默认 GBK，强制 UTF-8 避免中文/emoji 报错
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# ============================================================
# 练习 1：生成标准项目骨架的目录树字符串
# ============================================================
def exercise_1_skeleton_tree(project_name: str = "my-project") -> str:
    """TODO 1：生成一个标准 src layout 项目骨架的目录树字符串。

    要求返回的多行字符串里（去掉每行右侧空白后判断）必须包含以下关键行
    （顺序不限，但要有层次感）：
        my-project/
        pyproject.toml
        README.md
        src/
        my_package/
        __init__.py
        tests/
    提示：
        - 用 f-string 多行字符串最简单
        - 也可以定义一个嵌套 dict，递归打印（参考 demo.py 的 print_tree）
    本练习只要包含这些关键路径即算通过。
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return ""


# ============================================================
# 练习 2：解析 pyproject.toml 提取依赖列表
# ============================================================
# 一段简化的 pyproject.toml 内容，供练习 2 使用
SIMPLE_PYPROJECT = """\
[project]
name = "demo"
version = "0.2.0"
requires-python = ">=3.12"
dependencies = [
    "requests>=2.31",
    "rich>=13.0",
]

[project.optional-dependencies]
dev = ["ruff>=0.6", "pytest>=8.0"]
"""


def exercise_2_parse_dependencies(toml_text: str) -> list[str]:
    """TODO 2：用 tomllib 解析 toml_text，返回 [project].dependencies 列表。

    要求：
      - 用 tomllib.loads() 解析（Python 3.11+ 标准库）
      - 返回 data["project"]["dependencies"]（一个 list[str]）
      - 顺序与原文一致
    示例：
        exercise_2_parse_dependencies(SIMPLE_PYPROJECT)
        == ["requests>=2.31", "rich>=13.0"]
    提示：
        import tomllib
        data = tomllib.loads(toml_text)
        return data["project"]["dependencies"]
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return []


# ============================================================
# 练习 3：实现一个 cli 入口函数（console_scripts 风格）
# ============================================================
def exercise_3_cli_entry(argv: list[str]) -> int:
    """TODO 3：实现一个命令行入口函数。

    这正是 pyproject.toml 里 [project.scripts] mytool = "pkg.cli:main"
    所指向的函数。argv 是参数列表（不含程序名本身），返回 int 退出码。

    要求：
      - argv 为空 或 argv[0] 为 "-h"/"--help"：
          打印帮助信息（含 "usage" 字样），返回 0
      - argv[0] == "greet"：
          再取 argv[1] 作为名字（没有则用 "World"），
          打印 f"Hello, {name}!"，返回 0
      - argv[0] == "version"：
          打印 "1.0.0"，返回 0
      - 其它未知命令：
          打印 "unknown command"，返回 1
    注意：用 print 输出到 stdout（测试会用 redirect_stdout 捕获）。
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return 0


# ============================================================
# 练习 4：用 importlib.metadata 读取已安装包信息
# ============================================================
def exercise_4_package_info(name: str) -> tuple[str, str] | None:
    """TODO 4：用 importlib.metadata 读取已安装包的 (version, summary)。

    要求：
      - 用 importlib.metadata.metadata(name) 读取元信息
      - 返回 (version, summary)：
          version = m["Version"]
          summary = m.get("Summary", "")   # summary 可能缺失，用空字符串兜底
      - 包不存在时抛 PackageNotFoundError，请捕获并返回 None
    提示：
        from importlib.metadata import metadata, PackageNotFoundError
        try:
            m = metadata(name)
            return (m["Version"], m.get("Summary", ""))
        except PackageNotFoundError:
            return None
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return None


# ============================================================
# 主流程：自动校验所有练习（每题独立 try，不崩溃）
# ============================================================
def main() -> None:
    all_pass = True

    # ---- 练习 1 ----
    print("== 练习 1：标准项目骨架目录树 ==")
    try:
        tree = exercise_1_skeleton_tree("my-project")
        print(tree)
        stripped = "\n".join(line.rstrip() for line in tree.splitlines())
        for need in ["my-project", "pyproject.toml", "README.md",
                     "src", "my_package", "__init__.py", "tests"]:
            assert need in stripped, f"目录树应包含 {need!r}"
        print("  ✅ 通过\n")
    except AssertionError as e:
        print(f"  ❌ 未通过：{e}")
        print("  提示：用 f-string 多行字符串，列出根目录、pyproject.toml、")
        print("        README.md、src/my_package/__init__.py、tests/ 等\n")
        all_pass = False

    # ---- 练习 2 ----
    print("== 练习 2：解析 pyproject.toml 提取依赖 ==")
    try:
        deps = exercise_2_parse_dependencies(SIMPLE_PYPROJECT)
        print(f"  dependencies = {deps}")
        assert deps == ["requests>=2.31", "rich>=13.0"], \
            f"应为 ['requests>=2.31', 'rich>=13.0']，得到 {deps}"
        print("  ✅ 通过\n")
    except AssertionError as e:
        print(f"  ❌ 未通过：{e}")
        print("  提示：import tomllib; tomllib.loads(text)['project']['dependencies']\n")
        all_pass = False

    # ---- 练习 3 ----
    print("== 练习 3：cli 入口函数 ==")
    try:
        # help
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = exercise_3_cli_entry([])
        out = buf.getvalue()
        assert code == 0, f"无参数应返回 0，得到 {code}"
        assert "usage" in out.lower(), f"无参数应打印 usage 帮助，得到 {out!r}"

        # greet Alice
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = exercise_3_cli_entry(["greet", "Alice"])
        out = buf.getvalue().strip()
        print(f"  greet Alice -> 退出码 {code}, 输出 {out!r}")
        assert code == 0 and out == "Hello, Alice!", \
            f"greet Alice 应输出 'Hello, Alice!'，得到 {out!r}（码 {code}）"

        # greet (无名字，默认 World)
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = exercise_3_cli_entry(["greet"])
        out = buf.getvalue().strip()
        print(f"  greet       -> 退出码 {code}, 输出 {out!r}")
        assert code == 0 and out == "Hello, World!", \
            f"greet 无名应输出 'Hello, World!'，得到 {out!r}（码 {code}）"

        # version
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = exercise_3_cli_entry(["version"])
        out = buf.getvalue().strip()
        print(f"  version     -> 退出码 {code}, 输出 {out!r}")
        assert code == 0 and out == "1.0.0", \
            f"version 应输出 '1.0.0'，得到 {out!r}（码 {code}）"

        # 未知命令
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = exercise_3_cli_entry(["frobnicate"])
        out = buf.getvalue().strip()
        print(f"  frobnicate  -> 退出码 {code}, 输出 {out!r}")
        assert code == 1, f"未知命令应返回 1，得到 {code}"
        assert "unknown command" in out.lower(), \
            f"未知命令应打印 'unknown command'，得到 {out!r}"
        print("  ✅ 通过\n")
    except AssertionError as e:
        print(f"  ❌ 未通过：{e}")
        print("  提示：用 if/elif 分支处理 help/greet/version/未知；")
        print("        greet 默认名字 'World'；未知命令返回 1\n")
        all_pass = False

    # ---- 练习 4 ----
    print("== 练习 4：importlib.metadata 读取包信息 ==")
    try:
        from importlib.metadata import distributions
        # 先在当前环境里找一个确实存在的包名
        existing = None
        for d in distributions():
            nm = d.metadata.get("Name")
            if nm:
                existing = nm
                break

        if existing is None:
            # 极端情况：环境里没有任何已安装包
            print("  ⚠️ 当前环境没有已安装包，跳过正向测试")
        else:
            info = exercise_4_package_info(existing)
            print(f"  {existing}: {info}")
            assert info is not None, f"{existing!r} 应能读到信息，得到 None"
            version, summary = info
            assert isinstance(version, str) and version != "", \
                f"version 应是非空字符串，得到 {version!r}"
            assert isinstance(summary, str), \
                f"summary 应是字符串，得到 {summary!r}"

        # 不存在的包应返回 None（不抛异常）
        none_info = exercise_4_package_info("this-package-does-not-exist-xyz-123")
        print(f"  不存在的包 -> {none_info}")
        assert none_info is None, "不存在的包应返回 None"
        print("  ✅ 通过\n")
    except AssertionError as e:
        print(f"  ❌ 未通过：{e}")
        print("  提示：from importlib.metadata import metadata, PackageNotFoundError；")
        print("        try: m=metadata(name); return (m['Version'], m.get('Summary',''))")
        print("        except PackageNotFoundError: return None\n")
        all_pass = False

    # ---- 总结 ----
    if all_pass:
        print("🎉 全部练习完成！")
    else:
        print("⚠️ 有练习未通过，请根据上面的提示修改后重试。")


if __name__ == "__main__":
    main()
