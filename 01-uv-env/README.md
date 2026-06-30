# 课程 01 · Python 环境管理：uv 完全指南

uv 是 Astral 用 Rust 写的极速 Python 包/环境管理器，一个工具替代 `python`、`pip`、`venv`、`pyenv`、`pip-tools`、`poetry`、`pipx` 等多个工具。
本课程教你用 uv **完全掌管** Python 环境，后续所有课程都基于它。

## 学习目标

- 用 uv 管理 Python 解释器版本
- 用 uv 创建/激活虚拟环境
- 用 uv 安装/锁定/同步依赖
- 用 uv 直接运行脚本（`uv run`）
- 用 uv 管理项目（`pyproject.toml`）
- 用 uv 安装命令行工具（`uv tool`）

## 一、为什么用 uv

| 传统方式 | uv 方式 |
| -------- | ------- |
| 系统装 Python，版本冲突 | `uv python install` 托管多版本 |
| `python -m venv` | `uv venv`（快 10-100 倍） |
| `pip install` | `uv pip install` / `uv add` |
| `pip freeze > requirements.txt` | `uv lock`（生成 uv.lock） |
| 手动激活虚拟环境 | `uv run` 自动用项目环境 |

## 二、Python 解释器管理

```powershell
# 查看可安装的 Python 版本
uv python list

# 安装某个版本
uv python install 3.12

# 查看已安装
uv python list --only-installed

# 固定项目 Python 版本
uv python pin 3.12
```

## 三、虚拟环境

```powershell
uv venv                       # 在当前目录建 .venv（默认用已托管 Python）
uv venv --python 3.12         # 指定 Python 版本
uv venv myenv                 # 指定环境目录名

# 激活（PowerShell）
.venv\Scripts\Activate.ps1
# 退出
deactivate
```

> 多数情况下你**不需要手动激活**，`uv run` 会自动用 `.venv`。

## 四、运行脚本：uv run

`uv run` 会在项目的虚拟环境中执行命令，环境不存在则自动创建。

```powershell
uv run demo.py                # 运行脚本
uv run python -c "print(1+1)" # 运行一行
uv run python                 # 进入 REPL
```

## 五、依赖管理（项目级）

```powershell
uv init                       # 初始化项目（生成 pyproject.toml）
uv add requests               # 添加依赖到 pyproject.toml 并安装
uv add --dev pytest           # 添加开发依赖
uv remove requests            # 移除依赖
uv sync                       # 按 uv.lock 同步安装全部依赖
uv lock                       # 重新解析锁定依赖
uv tree                       # 查看依赖树
```

## 六、pip 兼容接口

```powershell
uv pip install requests
uv pip install -r requirements.txt
uv pip list
uv pip freeze
uv pip uninstall requests
```

## 七、命令行工具（uv tool，替代 pipx）

```powershell
uv tool install ruff          # 全局安装 CLI 工具到隔离环境
uv tool run ruff check .      # 临时运行（uvx 是其别名）
uv tool list
uv tool upgrade ruff
uv tool uninstall ruff
```

## 八、运行本课程示例

```powershell
cd d:\python-learning\01-uv-env
uv run demo.py
```

## 练习

见 [exercises.py](exercises.py)，按提示完成 TODO。
