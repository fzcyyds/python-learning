# 课程 13 · 项目工程化：用 uv 管理一个完整的 Python 项目

这是整个系列的**收尾课程**。前面 12 节课我们学完了语法、控制流、数据结构、函数模块、OOP、文件异常、迭代器/生成器/装饰器、标准库、第三方库、异步编程……这些是「写代码」的能力。这一节讲的是「**把代码组织成一个工程项目**」的能力——让它可安装、可测试、可复现、可发布。

核心工具是 **uv**：一个用 Rust 写的、极快的 Python 包与环境管理器，一个工具替代了 pip / pip-tools / virtualenv / pyenv / poetry 等一整套工具链。

本课程只用标准库，无需任何第三方依赖。

## 学习目标

- 理解现代 Python 项目的**目录结构**（src layout vs flat layout、tests/、docs/、examples/、.gitignore）
- 看懂并能编写 **pyproject.toml**：`[project]`、`[project.optional-dependencies]`、`[build-system]`、`[tool.uv]`、`[tool.ruff]`、`[project.scripts]`
- 掌握 **uv 项目工作流**完整流程：`uv init` → `uv add` → `uv add --dev` → `uv sync` → `uv lock` → `uv tree` → `uv run`
- 理解 **`.venv` 虚拟环境**与 **`uv.lock` 锁文件**的作用，知道为什么 lock 要提交 git、`.venv` 不要
- 了解 **ruff**（lint + format，替代 black+isort+flake8）、**mypy / pyright** 类型检查、**pre-commit** 预提交钩子
- 了解 **`uv build`** 打包构建（wheel + sdist）与 **`uv publish`** 发布到 PyPI（只讲不实操）
- 理解**语义化版本**（SemVer）、`__version__`、dynamic version
- 理解 **`[project.scripts]` 入口点**：让包安装后变成命令行命令
- 会用 `importlib.metadata` 读取已安装包的元信息
- 知道 **README / CHANGELOG / LICENSE** 的作用

---

## 一、现代项目目录结构

### src layout（推荐，中大型项目）

```
my-project/
├── .gitignore            # 忽略 __pycache__/、.venv/、dist/、*.egg-info
├── .python-version       # 固定 Python 版本（uv 用），例如 3.12
├── README.md             # 项目门面：是什么、怎么装、怎么用
├── CHANGELOG.md          # 变更日志（Keep a Changelog 风格）
├── LICENSE               # 开源协议：MIT / Apache-2.0 / GPL
├── pyproject.toml        # 单一配置文件：元信息 + 依赖 + 工具配置
├── uv.lock               # 锁文件：精确锁定所有依赖版本（要提交 git）
├── src/                  # ← src layout：源码放在 src/ 下
│   └── my_package/
│       ├── __init__.py   # 暴露 __version__、公开 API
│       ├── __main__.py   # 支持 python -m my_package
│       ├── core.py       # 核心逻辑
│       ├── cli.py        # 命令行入口（被 [project.scripts] 引用）
│       └── py.typed      # 空文件，标记包提供类型注解（PEP 561）
├── tests/                # 测试目录（与 src 平级）
│   ├── __init__.py
│   ├── test_core.py      # test_ 前缀的函数
│   └── conftest.py       # pytest fixture
├── docs/                 # 文档（MkDocs / Sphinx）
├── examples/             # 使用示例
└── .venv/                # 虚拟环境（uv sync 自动创建，不提交）
```

### flat layout（扁平布局，小项目可用）

```
my-project/
├── pyproject.toml
├── my_package/           # 包直接在根目录
│   ├── __init__.py
│   └── core.py
└── tests/
```

**src layout 的好处**：运行测试时只能 `import` 到「已安装」的包，避免误用当前目录的源码，从而和真实用户环境一致。中大型项目推荐 src layout。

### `.gitignore` 典型内容

```gitignore
# Python 生成物
__pycache__/
*.py[oc]
build/
dist/
wheels/
*.egg-info

# 虚拟环境（每人本地生成，不提交）
.venv
```

---

## 二、pyproject.toml 详解

`pyproject.toml` 是现代 Python 项目的**单一配置文件**（PEP 517/518/621），替代了过去的 `setup.py` + `setup.cfg` + `requirements.txt`。

```toml
# ---- 1. 项目元信息（PEP 621）----
[project]
name = "my-package"                       # PyPI 上的唯一标识，用连字符
version = "0.1.0"                         # 语义化版本 SemVer
description = "一个示例包"
readme = "README.md"                      # 长描述从 README.md 读取
requires-python = ">=3.12"                # 支持的 Python 版本
authors = [
    { name = "Alice", email = "alice@example.com" },
]
dependencies = [                          # 运行时必需依赖（uv add 写到这里）
    "requests>=2.31",
    "rich>=13.0",
]

# ---- 2. 可选依赖组（uv add --extra / --group）----
[project.optional-dependencies]
dev = ["ruff>=0.6", "mypy>=1.10", "pytest>=8.0"]
docs = ["mkdocs>=1.6"]

# ---- 3. 命令行入口点 ----
[project.scripts]
mycli = "my_package.cli:main"             # 安装后终端可用 mycli 命令

# ---- 4. 构建后端（uv build 用它打包）----
[build-system]
requires = ["uv_build>=0.5,<0.6"]         # 构建时需要的依赖
build-backend = "uv_build"                # 也可用 hatchling / setuptools

# ---- 5. uv 专属配置 ----
[tool.uv]
dev-dependencies = ["pytest>=8.0"]        # uv add --dev 写到这里

# ---- 6. ruff 配置（lint + format）----
[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]       # 启用的规则集
```

### 字段速查

| 字段 | 作用 | 示例 |
|------|------|------|
| `name` | 包名（PyPI 唯一标识，连字符） | `my-package` |
| `version` | 语义化版本 | `0.1.0` |
| `requires-python` | Python 版本范围 | `>=3.12` |
| `dependencies` | 运行时必需依赖 | `requests>=2.31` |
| `optional-dependencies` | 可选依赖组 | `dev: ruff/mypy/pytest` |
| `scripts` | 命令行入口点 | `mycli = my_package.cli:main` |
| `build-system` | 构建后端 | `uv_build` |
| `tool.uv` | uv 专属配置 | `dev-dependencies` |
| `tool.ruff` | ruff 配置 | `line-length=100` |

> **build-system = uv 的写法**：`requires = ["uv_build>=0.5,<0.6"]`，`build-backend = "uv_build"`。也可选 `hatchling`、`setuptools` 等后端。

---

## 三、uv 项目工作流（完整流程）

```bash
# 1. 初始化一个新项目（生成 pyproject.toml、src/、.python-version 等）
uv init my-project
cd my-project

# 2. 添加运行时依赖（写入 [project].dependencies）
uv add requests rich

# 3. 添加开发依赖（写入 [tool.uv].dev-dependencies）
uv add --dev pytest ruff mypy

# 4. 同步环境：根据 pyproject.toml 创建/更新 .venv 并安装所有依赖
uv sync

# 5. 锁定依赖：生成/更新 uv.lock（精确到每个包的版本和 hash）
uv lock

# 6. 查看依赖树
uv tree

# 7. 在项目环境里运行命令/脚本
uv run python -c "import my_package; print(my_package.__version__)"
uv run pytest
uv run mycli              # 运行 [project.scripts] 定义的命令
```

### `uv init` 的常用选项

| 选项 | 作用 |
|------|------|
| `uv init` | 默认：生成一个 app 项目（带 `main.py`，flat layout） |
| `uv init --lib` | 生成一个**库**项目（src layout，可被别人 import） |
| `uv init --app` | 生成一个**应用**项目（默认即 app） |
| `uv init --package` | 项目会**打包**（含 `[build-system]` + `src/` layout，可安装） |
| `uv init --no-readme` | 不生成 `README.md` |

```bash
uv init --lib --package my-lib    # 一个可打包的库项目（推荐用于发布）
```

### `.venv` 与 `uv.lock`

- **`.venv/`**：虚拟环境目录，由 `uv sync` 自动创建。**不提交 git**（每人本地生成）。
- **`uv.lock`**：锁文件，精确记录所有依赖（包括依赖的依赖）的版本和 hash。**要提交 git**，保证团队所有人、CI、部署拿到的环境完全一致——这就是「**可复现构建**」。

> 为什么 `.venv` 不提交、`uv.lock` 要提交？因为 `.venv` 是平台相关的二进制产物，体积大且不可移植；`uv.lock` 是纯文本、平台无关，配合 `uv sync` 能在任何机器上还原出等价环境。

---

## 四、代码质量工具

### ruff：lint + format（一个工具替代 black + isort + flake8）

```bash
uvx ruff check .          # 检查代码风格/错误（lint）
uvx ruff check . --fix    # 自动修复能修的
uvx ruff format .         # 格式化代码（替代 black）
```

`uvx` = `uv tool run`，临时运行一个命令行工具而不污染项目环境。ruff 规则在 `[tool.ruff.lint]` 里配置：

```toml
[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]
# E=pycodestyle, F=pyflakes, I=isort, UP=pyupgrade, B=flake8-bugbear
```

### 类型检查：mypy / pyright

```bash
uvx mypy src/             # 静态类型检查
```

- **mypy**：Python 生态最经典的类型检查器
- **pyright**：微软出品，更快，VS Code 的 Pylance 基于它

类型注解让 IDE 智能提示更准，也能在运行前 catch 掉一类错误。`py.typed` 空文件标记你的包提供了类型注解（PEP 561）。

### 预提交钩子 pre-commit

```bash
uvx pre-commit install    # 安装 git hook
```

配置 `.pre-commit-config.yaml`，让每次 `git commit` 前自动跑 ruff/mypy 等，不通过就拒绝提交，把问题挡在进入仓库之前。

---

## 五、打包构建与发布

### 打包：`uv build`

```bash
uv build                 # 生成 dist/ 目录，里面有两个文件：
#   my_package-0.1.0-py3-none-any.whl   # wheel：预编译的安装包（优先用）
#   my_package-0.1.0.tar.gz             # sdist：源码包
```

构建用 `[build-system]` 指定的后端（如 `uv_build` / `hatchling` / `setuptools`）。

### 发布：`uv publish`（只讲不实操）

```bash
uv publish               # 把 dist/ 里的包上传到 PyPI
```

发布到 [PyPI](https://pypi.org) 后，全世界都能 `pip install my-package` 或 `uv add my-package`。需要 PyPI 账号和 API token。**本课程不实操发布**。

---

## 六、版本管理

### 语义化版本（SemVer）

`MAJOR.MINOR.PATCH`，例如 `1.4.2`：

- **MAJOR**：不兼容的 API 变更（破坏性改动）
- **MINOR**：向后兼容的新功能
- **PATCH**：向后兼容的 bug 修复

### `__version__` 与 dynamic version

最简单的方式是 `pyproject.toml` 里写死 `version = "0.1.0"`，并在 `src/my_package/__init__.py` 里同步：

```python
__version__ = "0.1.0"
```

避免两处版本号不一致，可以用 **dynamic version**——让 `pyproject.toml` 从 `__init__.py` 里读：

```toml
[project]
dynamic = ["version"]

[tool.uv]
# 从 my_package.__init__.py 的 __version__ 读取
version-source = "module"
```

这样只需在一个地方维护版本号。

---

## 七、入口点 `[project.scripts]`

```toml
[project.scripts]
mycli = "my_package.cli:main"
```

含义：安装本包后，会在 `.venv/Scripts/`（Windows）或 `.venv/bin/`（Unix）下生成可执行文件 `mycli`，运行它等价于调用 `my_package/cli.py` 里的 `main()` 函数。

```python
# src/my_package/cli.py
import sys

def main() -> int:
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print("mycli - 用法: mycli [name]")
        return 0
    print(f"你好，{args[0]}！")
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

```bash
uv run mycli            # 用 uv 运行入口点
mycli Alice             # 安装到全局后直接运行
```

入口函数通常返回 `int` 退出码（0 成功，非 0 失败）。`__main__.py` 让包支持 `python -m my_package` 运行，是入口点的补充。

---

## 八、用 importlib.metadata 读取已安装包信息

`importlib.metadata`（Python 3.8+ 标准库）可读取「已安装」发行版的元信息：

```python
from importlib.metadata import metadata, distributions, PackageNotFoundError

# 读取某个包的元信息
m = metadata("requests")
print(m["Name"], m["Version"], m.get("Summary", ""))

# 遍历所有已安装发行版
for d in distributions():
    print(d.metadata["Name"], d.version)

# 包不存在时抛 PackageNotFoundError
try:
    metadata("not-exist")
except PackageNotFoundError:
    print("没装")
```

实际用途：在程序里读取自己依赖的包版本、做版本兼容判断等。

---

## 九、README / CHANGELOG / LICENSE

| 文件 | 作用 |
|------|------|
| **README.md** | 项目门面：是什么、怎么装、怎么用、示例。PyPI 页面也会显示它。 |
| **CHANGELOG.md** | 变更日志：每个版本改了什么。推荐 [Keep a Changelog](https://keepachangelog.com/) 风格。 |
| **LICENSE** | 开源协议。MIT 最宽松，Apache-2.0 含专利授权，GPL 有传染性。 |

---

## 运行方式

确保在 `13-project-engineering` 目录下：

```bash
# 运行示例（展示项目结构、pyproject.toml 字段、入口点、importlib.metadata）
uv run demo.py

# 完成练习后验证
uv run exercises.py
```

本课程无需 `pyproject.toml`，`uv run` 会用托管好的 Python 3.12 直接运行脚本。

---

## 练习

见 `exercises.py`，共 4 题：

1. **生成标准项目骨架的目录树字符串**：返回一个包含 `pyproject.toml`、`src/my_package/__init__.py`、`tests/` 等关键路径的多行字符串。
2. **解析 pyproject.toml 提取依赖列表**：用 `tomllib.loads()` 从一段 TOML 文本里取出 `[project].dependencies`。
3. **实现一个 cli 入口函数**（console_scripts 风格）：处理 `greet` / `version` / 未知命令，返回退出码。
4. **用 importlib.metadata 读取包信息**：给定包名返回 `(version, summary)`，包不存在时返回 `None`。

每个函数有 `assert` 自动校验，未完成时给出友好提示且不会崩溃。建议先自己写，写完再运行检查。
