"""课程 13 · 项目工程化 示例代码

运行方式（确保在 13-project-engineering 目录下）：
    uv run demo.py

本课程是整个系列的收尾，串起前面所有内容，重点讲如何用 uv 把一个
Python 项目「工程化」管理。本脚本只用标准库（tomllib / importlib.metadata
等），演示：
  1. 一个规范的现代 Python 项目长什么样（src layout 目录树 + 每个文件作用）
  2. pyproject.toml 关键字段讲解（用 tomllib 解析一份示例配置）
  3. [project.scripts] 入口点：让包安装后变成命令行命令
  4. 用 importlib.metadata 读取已安装包的元信息
"""
from __future__ import annotations

import sys
import tomllib

# Windows 控制台默认 GBK，遇到中文/emoji 会 UnicodeEncodeError
# 强制 stdout/stderr 用 UTF-8，是跨平台脚本的标准做法
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# ============================================================
# 一、现代 Python 项目的理想目录结构
# ============================================================

# 用嵌套字典描述一个「规范的」Python 项目（src layout）
# key   = 文件/目录名
# value = {"desc": 说明, "children": {子名: ...}}（叶子节点没有 children）
PROJECT_TREE: dict = {
    "my-project/": {
        "desc": "项目根目录（名字即仓库名，用连字符 kebab-case）",
        "children": {
            ".gitignore": {"desc": "Git 忽略规则：__pycache__/、.venv/、dist/、*.egg-info 等"},
            ".python-version": {"desc": "uv 用：固定 Python 版本，例如 3.12"},
            "README.md": {"desc": "项目门面：是什么、怎么装、怎么用、示例"},
            "CHANGELOG.md": {"desc": "变更日志：每个版本改了什么（Keep a Changelog 风格）"},
            "LICENSE": {"desc": "开源协议：MIT / Apache-2.0 / GPL 等"},
            "pyproject.toml": {"desc": "现代 Python 项目的「单一配置文件」(元信息+依赖+工具配置)"},
            "uv.lock": {"desc": "uv 锁文件：锁定所有依赖精确版本，保证可复现构建（要提交 git）"},
            "src/": {
                "desc": "src layout：把包放在 src/ 下，避免测试时误用源码而非安装版",
                "children": {
                    "my_package/": {
                        "desc": "真正的 Python 包（包名用下划线 snake_case）",
                        "children": {
                            "__init__.py": {"desc": "包入口；可在此暴露 __version__ 与公开 API"},
                            "__main__.py": {"desc": "支持 python -m my_package 运行"},
                            "core.py": {"desc": "核心业务逻辑"},
                            "cli.py": {"desc": "命令行入口函数（被 [project.scripts] 引用）"},
                            "py.typed": {"desc": "空文件，标记本包提供类型注解（PEP 561）"},
                        },
                    }
                },
            },
            "tests/": {
                "desc": "测试目录（与 src 平级，pytest 默认能发现）",
                "children": {
                    "__init__.py": {"desc": "可选；让测试用包名导入"},
                    "test_core.py": {"desc": "单元测试：test_ 前缀的函数"},
                    "conftest.py": {"desc": "pytest fixture 与共享配置"},
                },
            },
            "docs/": {"desc": "文档目录：MkDocs / Sphinx 源文件"},
            "examples/": {"desc": "示例代码：展示如何使用本包"},
            ".venv/": {"desc": "虚拟环境（由 uv sync 自动创建，不提交 git）"},
        },
    }
}

# flat layout 对照示例：包直接放在项目根目录
FLAT_LAYOUT_NOTE = """\
flat layout（扁平布局，简单项目可用）：
    my-project/
    ├── pyproject.toml
    ├── my_package/        # 包直接在根目录，不在 src/ 下
    │   ├── __init__.py
    │   └── core.py
    └── tests/
src layout 的好处：运行测试时只能 import 到「已安装」的包，避免误用
当前目录的源码，从而和真实用户环境一致。中大型项目推荐 src layout。
"""


def print_tree(node: dict, prefix: str = "") -> None:
    """递归打印目录树，带 ├── / └── 连接符。"""
    children = node.get("children", {})
    items = list(children.items())
    last_idx = len(items) - 1
    for i, (name, child) in enumerate(items):
        is_last = i == last_idx
        connector = "└── " if is_last else "├── "
        desc = child.get("desc", "")
        line = f"{prefix}{connector}{name}"
        if desc:
            line += f"  # {desc}"
        print(line)
        if child.get("children"):
            new_prefix = prefix + ("    " if is_last else "│   ")
            print_tree(child, new_prefix)


def demo_project_layout() -> None:
    print("=" * 72)
    print("一、一个规范的现代 Python 项目长什么样（src layout）")
    print("=" * 72)

    root_name, root_node = next(iter(PROJECT_TREE.items()))
    print(f"\n{root_name}  # {root_node['desc']}")
    print_tree(root_node)

    print("\n-- 对比：flat layout --")
    print(FLAT_LAYOUT_NOTE)

    print("要点：")
    print("  · src layout 把源码放进 src/，测试时 import 的是「安装版」，更安全")
    print("  · tests/ 与 src/ 平级；docs/ 放文档；examples/ 放使用示例")
    print("  · .gitignore 必须忽略 __pycache__/、.venv/、dist/、*.egg-info")
    print("  · uv.lock 要提交 git，.venv/ 不要提交（每个人本地生成）")


# ============================================================
# 二、pyproject.toml 关键字段讲解
# ============================================================

# 一份覆盖常见字段的示例 pyproject.toml（用三引号字符串保存，便于用 tomllib 解析）
SAMPLE_PYPROJECT = """\
[project]
name = "my-package"
version = "0.1.0"
description = "一个用于演示项目工程化的示例包"
readme = "README.md"
requires-python = ">=3.12"
authors = [
    { name = "Alice", email = "alice@example.com" },
]
dependencies = [
    "requests>=2.31",
    "rich>=13.0",
]

[project.optional-dependencies]
dev = [
    "ruff>=0.6",
    "mypy>=1.10",
    "pytest>=8.0",
]
docs = ["mkdocs>=1.6"]

[project.scripts]
mycli = "my_package.cli:main"

[build-system]
requires = ["uv_build>=0.5,<0.6"]
build-backend = "uv_build"

[tool.uv]
dev-dependencies = ["pytest>=8.0"]

[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]
"""

# 字段含义说明表：key -> (含义, 演示值)
PYPROJECT_FIELDS: list[tuple[str, str, str]] = [
    ("name", "包名（PyPI 上的唯一标识，用连字符）", "my-package"),
    ("version", "语义化版本号（SemVer: MAJOR.MINOR.PATCH）", "0.1.0"),
    ("description", "一句话简介，显示在 PyPI 页面", "一个用于演示项目工程化的示例包"),
    ("requires-python", "支持的 Python 版本范围", ">=3.12"),
    ("authors", "作者列表（name + email）", "Alice <alice@example.com>"),
    ("dependencies", "运行时必需依赖（uv add 写到这里）", "requests>=2.31, rich>=13.0"),
    ("optional-dependencies", "可选依赖组（uv add --group / --extra）", "dev: ruff/mypy/pytest; docs: mkdocs"),
    ("scripts", "命令行入口点：安装后变成命令", "mycli = my_package.cli:main"),
    ("build-system", "构建后端（uv build 用它打包）", "uv_build"),
    ("tool.uv", "uv 专属配置（dev 依赖等）", "dev-dependencies: pytest>=8.0"),
    ("tool.ruff", "ruff 配置（lint + format）", "line-length=100, select=E/F/I/UP/B"),
]


def demo_pyproject() -> None:
    print("\n" + "=" * 72)
    print("二、pyproject.toml 关键字段讲解")
    print("=" * 72)

    print("\n下面是一份示例 pyproject.toml 原文：")
    print("-" * 72)
    print(SAMPLE_PYPROJECT, end="")
    print("-" * 72)

    # 用标准库 tomllib 解析（Python 3.11+ 内置）
    data = tomllib.loads(SAMPLE_PYPROJECT)

    print("用 tomllib.loads() 解析后，关键字段逐个讲解：\n")
    for key, meaning, demo_val in PYPROJECT_FIELDS:
        print(f"  [{key}]")
        print(f"    作用: {meaning}")
        print(f"    示例: {demo_val}")

    print("\n字段分组说明：")
    proj = data["project"]
    print(f"  · [project]            运行时元信息：name/version/dependencies 等")
    print(f"  · [project.optional-dependencies]  可选依赖组，按需安装：")
    for group, deps in proj["optional-dependencies"].items():
        print(f"      {group}: {deps}")
    print(f"  · [project.scripts]    入口点：")
    for cmd, target in proj["scripts"].items():
        print(f"      {cmd} -> {target}")
    print(f"  · [build-system]       构建后端：requires={data['build-system']['requires']}, "
          f"build-backend={data['build-system']['build-backend']}")
    print(f"  · [tool.uv]            uv 专属配置：{data['tool']['uv']}")
    print(f"  · [tool.ruff]          ruff 配置：line-length={data['tool']['ruff']['line-length']}")


# ============================================================
# 三、[project.scripts] 入口点演示
# ============================================================

def cli_main(argv: list[str] | None = None) -> int:
    """模拟一个命令行入口函数（console_scripts 风格）。

    这正是 pyproject.toml 里写：
        [project.scripts]
        mycli = "my_package.cli:main"
    之后，安装本包（uv sync / pip install .），终端输入 `mycli` 就会
    调用这个函数。返回 int 作为进程退出码（0 表示成功）。
    """
    args = list(sys.argv[1:] if argv is None else argv)

    if not args or args[0] in ("-h", "--help"):
        print("mycli - 一个示例命令行工具")
        print("用法:")
        print("  mycli              打印一句问候")
        print("  mycli <名字>       向指定名字打招呼")
        print("  mycli --version    显示版本号")
        return 0

    if args[0] in ("-v", "--version"):
        print("mycli 0.1.0")
        return 0

    name = args[0]
    print(f"你好，{name}！这是 my_package.cli:main 在工作。")
    return 0


def demo_entry_point() -> None:
    print("\n" + "=" * 72)
    print("三、[project.scripts] 入口点：让包变成命令行命令")
    print("=" * 72)

    print("""
在 pyproject.toml 里写：

    [project.scripts]
    mycli = "my_package.cli:main"

含义：安装本包后，会在 .venv/Scripts/ (Windows) 或 .venv/bin/ (Unix) 下
生成一个可执行文件 mycli，运行它就等价于调用 my_package/cli.py 里的 main()。

下面用同一个函数模拟「直接调用」与「带参数调用」两种情况：""")

    print("\n[1] 模拟终端输入: mycli")
    print("-" * 40)
    code1 = cli_main([])
    print(f"  (退出码 {code1})")

    print("\n[2] 模拟终端输入: mycli Alice")
    print("-" * 40)
    code2 = cli_main(["Alice"])
    print(f"  (退出码 {code2})")

    print("\n[3] 模拟终端输入: mycli --version")
    print("-" * 40)
    code3 = cli_main(["--version"])
    print(f"  (退出码 {code3})")

    print("""
要点：
  · 入口函数签名通常是 main() -> int 或 main(argv=None) -> int
  · 返回 0 表示成功，非 0 表示失败（被 shell 用 $? 读取）
  · 用 uv run mycli 也能调用（无需全局安装）
  · __main__.py 让包支持 python -m my_package 运行，是入口点的补充""")


# ============================================================
# 四、用 importlib.metadata 读取已安装包元信息
# ============================================================

def demo_importlib_metadata() -> None:
    print("\n" + "=" * 72)
    print("四、用 importlib.metadata 读取已安装包元信息")
    print("=" * 72)

    # importlib.metadata 是 Python 3.8+ 标准库，可读取「已安装」发行版的元信息
    try:
        from importlib.metadata import distributions, metadata, PackageNotFoundError
    except ImportError:  # 理论上 3.12 一定有，这里做教学示范
        print("importlib.metadata 不可用（需要 Python 3.8+）。")
        return

    dists = list(distributions())
    print(f"\n当前环境共有 {len(dists)} 个已安装发行版：")
    for d in dists[:8]:
        name = d.metadata.get("Name", "?")
        ver = d.version
        print(f"  - {name} == {ver}")
    if len(dists) > 8:
        print(f"  ... 还有 {len(dists) - 8} 个省略")

    # 挑一个存在的包，读取它的完整元信息
    target = None
    for d in dists:
        nm = d.metadata.get("Name")
        if nm:
            target = nm
            break

    if target is None:
        print("\n当前环境没有任何已安装包，跳过元信息展示。")
        return

    print(f"\n读取 {target!r} 的完整元信息（用 metadata()）：")
    try:
        m = metadata(target)
    except PackageNotFoundError:
        print(f"  {target} 未安装？")
        return

    for key in ["Name", "Version", "Summary", "Author", "Author-email",
                "License", "Requires-Python", "Requires-Dist"]:
        val = m.get(key, "（无）")
        print(f"  {key}: {val}")

    print("""
要点：
  · importlib.metadata.metadata(name) 返回一个类似 dict 的对象（email.Message）
  · distributions() 可遍历所有已安装发行版
  · 读不存在的包会抛 PackageNotFoundError，要 try/except
  · 实际用途：在程序里读取自己依赖的包版本、做版本兼容判断等""")


# ============================================================
# 主流程
# ============================================================

def main() -> None:
    print("课程 13 · 项目工程化 — demo")
    print("用 uv 把一个 Python 项目工程化管理，串起前面所有课程。\n")

    demo_project_layout()        # 1. 项目目录结构
    demo_pyproject()             # 2. pyproject.toml 字段
    demo_entry_point()           # 3. [project.scripts] 入口点
    demo_importlib_metadata()    # 4. importlib.metadata

    print("\n" + "=" * 72)
    print("总结：一个工程化的 Python 项目 = 规范目录结构 + pyproject.toml")
    print("      + uv 工作流(init/add/sync/lock/run/build) + 质量工具(ruff/mypy)")
    print("      + 入口点 + 可复现的 uv.lock + README/CHANGELOG/LICENSE")
    print("=" * 72)


if __name__ == "__main__":
    main()
