# Python 全栈常见用法 + uv 环境管理 · 学习工程

![License](https://img.shields.io/badge/license-Apache--2.0-blue)
![Python](https://img.shields.io/badge/python-3.12-blue)
![uv](https://img.shields.io/badge/uv-0.11.24-blue)
![Courses](https://img.shields.io/badge/courses-13-green)

本工程通过 **13 门可实践课程** 系统覆盖 Python 常见用法，并以 **[uv](https://docs.astral.sh/uv/)** 作为唯一的 Python 环境管理工具。
所有课程代码均可用 `uv run` 直接运行，**无需手动配置系统 Python**——Python 解释器由 uv 托管，工程间依赖完全隔离。

仓库地址：<https://github.com/YOUR_GITHUB_USERNAME/python-learning>

---

## 快速开始（部署 / 本地运行）

### 1. 安装 uv

uv 是唯一的运行前提，它会自动托管 Python，**不需要** 你预先安装 Python。

**Windows (PowerShell)：**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**macOS / Linux：**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

安装后重开终端，验证：

```powershell
uv --version
```

### 2. 克隆仓库

```powershell
git clone https://github.com/YOUR_GITHUB_USERNAME/python-learning.git
cd python-learning
```

### 3. 运行任意课程

每门课程都是独立可运行的，进入目录后 `uv run` 即可：

```powershell
cd 01-uv-env
uv run demo.py        # 运行示例
uv run exercises.py   # 运行练习（按 TODO 填写后再跑）
```

> uv 首次运行会自动下载并托管所需 Python（cpython-3.12），无需手动安装。

### 4. 需要第三方库的课程（如 10-third-party）

课程 10 演示用 uv 管理第三方依赖，首次运行需安装依赖：

```powershell
cd 10-third-party
uv sync               # 按 uv.lock 同步安装全部依赖
uv run demo.py
```

---

## 环境前提

- 已安装 [uv](https://docs.astral.sh/uv/)（开发时版本 0.11.24）
- Python 由 uv 托管（cpython-3.12.13），**不需要** 系统自带 Python
- 在工程根目录执行所有命令

快速自检：

```powershell
uv --version
uv python list --only-installed
```

## 学习路径（建议按顺序）

| 序号 | 课程目录 | 主题 | 核心技能 |
| ---- | -------- | ---- | -------- |
| 01 | [01-uv-env](01-uv-env) | Python 环境管理：uv 完全指南 | python 版本管理、venv、依赖、pyproject.toml、uv run/sync/lock/tool |
| 02 | [02-syntax-basics](02-syntax-basics) | 基础语法 | 变量、数据类型、运算符、字符串、f-string、类型注解 |
| 03 | [03-control-flow](03-control-flow) | 流程控制 | if/for/while、match-case、推导式、break/continue |
| 04 | [04-data-structures](04-data-structures) | 数据结构 | list/tuple/dict/set、collections、嵌套与推导式 |
| 05 | [05-functions-modules](05-functions-modules) | 函数与模块 | 参数、lambda、高阶函数、模块/包、import 机制 |
| 06 | [06-oop](06-oop) | 面向对象编程 | 类、继承、多态、@property、特殊方法、dataclass |
| 07 | [07-files-exceptions](07-files-exceptions) | 文件与异常 | 读写、pathlib、try/except、自定义异常、上下文管理器 |
| 08 | [08-iterators-generators-decorators](08-iterators-generators-decorators) | 高级特性 | 迭代器、生成器、装饰器、functools |
| 09 | [09-stdlib](09-stdlib) | 常用标准库 | os/sys/json/datetime/re/pathlib/itertools/logging |
| 10 | [10-third-party](10-third-party) | 第三方库实践 | requests、numpy、pandas、matplotlib（uv 管理依赖） |
| 11 | [11-async](11-async) | 异步编程 | asyncio、async/await、gather、create_task |
| 12 | [12-testing](12-testing) | 测试与调试 | pytest、fixture、parametrize、logging、pdb |
| 13 | [13-project-engineering](13-project-engineering) | 项目工程化 | 项目结构、pyproject.toml、uv init/add/sync、ruff、打包 |

另附 [99-isolation-demo](99-isolation-demo)：用两个装了同一包不同版本的小工程，直观演示 uv 的工程隔离原理。

## 每门课程的结构

```
NN-xxx/
├── README.md        # 知识点讲解 + 运行说明 + 练习题
├── demo.py          # 示例代码（可直接 uv run）
└── exercises.py     # 练习模板（含 TODO + assert 自动校验）
```

## 通用运行方式

进入任意课程目录后：

```powershell
# 运行示例
uv run demo.py

# 运行练习（自己先填 TODO）
uv run exercises.py

# 若该课程需要第三方库，先在课程目录下
uv init --no-readme       # 仅首次，生成 pyproject.toml
uv add requests           # 按需添加
uv run demo.py
```

> 课程 01 会完整演示 uv 的所有常用命令，请务必先学。

## 学习建议

1. **先做 01**：把 uv 用熟，后续课程都依赖它。
2. **动手敲**：每门课的 `exercises.py` 必须自己写，写完再运行检查。
3. **能跑通**：每段代码用 `uv run` 实际执行一次，观察输出。
4. **改一改**：示例代码改参数、改逻辑，看行为变化。
5. **做笔记**：在每门课程下新建 `NOTES.md` 记下卡点。

## 贡献

欢迎提交 Issue 和 Pull Request：

- 发现 bug 或表述错误：提 Issue 说明课程和行号
- 想新增课程/练习：PR 请保持每门课 `README.md + demo.py + exercises.py` 三件套结构
- 代码请用 `uvx ruff check .` 和 `uvx ruff format .` 过一遍

## License

本项目采用 [Apache License 2.0](LICENSE) 授权。

Copyright 2026 YOUR_GITHUB_USERNAME

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
