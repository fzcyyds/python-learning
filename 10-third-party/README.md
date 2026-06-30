# 课程 10 · 第三方库实践：用 uv 管理依赖

Python 生态的强大在于 **PyPI** 上数十万个第三方库。本课程教你用 **uv** 管理项目依赖，并实践四个最常用的第三方库：

- **requests**：HTTP 客户端，访问网络 API
- **numpy**：数值计算基石，ndarray 向量化运算
- **pandas**：表格数据分析，DataFrame / CSV / 分组聚合
- **matplotlib**：数据可视化，折线 / 柱状 / 散点图

学完本课，你能独立搭建一个"拉数据 → 清洗 → 分析 → 画图"的小流水线。

## 学习目标

- 用 `uv init` / `uv add` / `uv remove` / `uv sync` / `uv lock` / `uv tree` 管理依赖
- 理解 `pyproject.toml` 和 `uv.lock` 的分工
- 用 requests 发起 GET/POST、处理 JSON、做异常与超时控制
- 用 numpy 创建 ndarray、做向量化运算、理解广播
- 用 pandas 读写 CSV、筛选、分组聚合、排序
- 用 matplotlib 画图并保存到文件（Agg 后端，无需 GUI）

## 一、用 uv 管理依赖（核心步骤）

> ⚠️ 第三方库**必须**先用 `uv add` 安装，否则 `uv run demo.py` 会 `ModuleNotFoundError`。

### 1.1 初始化项目

```powershell
cd d:\python-learning\10-third-party
uv init --no-readme --name third-party-demo   # 生成 pyproject.toml（不覆盖 README）
```

`uv init` 会在目录里生成 `pyproject.toml`，并可能附带一个默认的 `main.py` / `hello.py` / `src/`。**请删除这些多余文件**，只保留 `pyproject.toml` 和我们自己的 `demo.py` / `exercises.py`。

### 1.2 添加依赖

```powershell
uv add requests numpy pandas matplotlib
```

`uv add` 会同时做三件事：

1. 把依赖写进 `pyproject.toml` 的 `[project.dependencies]`
2. 解析依赖树，把锁定版本写进 `uv.lock`
3. 在 `.venv` 里安装这些包

### 1.3 运行示例

```powershell
uv run demo.py
```

`uv run` 会自动用项目 `.venv`（没有就自动创建并 `uv sync`）。

### 1.4 其他常用命令

| 命令 | 作用 |
| ---- | ---- |
| `uv remove requests` | 移除依赖（同步更新 toml/lock/环境） |
| `uv sync` | 按 `uv.lock` 精确同步环境（CI 复现利器） |
| `uv lock` | 重新解析并锁定依赖（不改环境） |
| `uv tree` | 打印依赖树，看谁依赖了谁 |
| `uv add --dev pytest` | 添加开发依赖（写到 `[dependency-groups]`） |
| `uv pip list` | 列出当前环境已装包（pip 兼容接口） |

### 1.5 pyproject.toml 长什么样

```toml
[project]
name = "third-party-demo"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = [
    "matplotlib",
    "numpy",
    "pandas",
    "requests",
]
```

`uv.lock` 则记录**所有传递依赖**的精确版本与哈希，是团队/CI 复现的关键，**应当提交到 git**（本工程为教学演示，`.gitignore` 忽略了它）。

## 二、requests：HTTP 客户端

```python
import requests

# GET 带查询参数
resp = requests.get(
    "https://httpbin.org/get",
    params={"q": "python", "page": 1},
    headers={"User-Agent": "demo/1.0"},
    timeout=5,
)
resp.raise_for_status()          # 4xx/5xx 抛 HTTPError
data = resp.json()               # 自动解析 JSON

# POST 发送 JSON
r = requests.post(
    "https://httpbin.org/post",
    json={"name": "Ada", "age": 30},
    timeout=5,
)
print(r.json())

# Session 复用连接（多次请求同一站点时更高效）
with requests.Session() as s:
    s.headers.update({"Authorization": "Bearer xxx"})
    r = s.get("https://httpbin.org/get", timeout=5)
```

常用异常：`requests.ConnectionError`（网络不通）、`requests.Timeout`（超时）、`requests.HTTPError`（状态码错误）、`requests.RequestException`（所有异常的基类）。

> 本课程 demo 用 `https://httpbin.org/get` 演示，并用 `try/except` 包裹——**无网络时不会崩溃**，会打印提示后继续跑后面的 numpy/pandas/matplotlib。

## 三、numpy：数值计算

```python
import numpy as np

a = np.array([1, 2, 3])               # 一维 ndarray
b = np.arange(12).reshape(3, 4)       # 3x4 矩阵
print(b.shape, b.ndim, b.dtype)       # (3, 4) 2 int64

# 向量化运算：比 list 快几十倍
a + 1                # [2 3 4]  广播
a * a                # [1 4 9]  逐元素
b.sum(axis=0)        # 按列求和
b[b > 5]             # 布尔索引

# 广播：不同形状按规则扩展
c = np.array([[1], [2], [3]])   # shape (3,1)
d = np.array([10, 20, 30, 40])  # shape (4,)
print((c + d).shape)             # (3, 4)
```

## 四、pandas：表格分析

```python
import pandas as pd

df = pd.read_csv("scores.csv")        # 读 CSV
df.to_csv("out.csv", index=False)     # 写 CSV

df.head()                              # 前 5 行
df[df["score"] >= 90]                  # 筛选
df.sort_values("score", ascending=False)
df.groupby("class")["score"].mean()    # 分组聚合
df.agg({"score": ["mean", "max", "min"]})
```

## 五、matplotlib：可视化

```python
import matplotlib
matplotlib.use("Agg")        # 用非交互后端，无需 GUI 即可保存图片
import matplotlib.pyplot as plt

plt.plot([1, 2, 3], [1, 4, 9])         # 折线
plt.bar(["A", "B", "C"], [3, 5, 2])     # 柱状
plt.scatter([1, 2, 3], [3, 2, 5])       # 散点
plt.savefig("output.png")              # 保存到文件
plt.close()
```

## 运行方式

```powershell
cd d:\python-learning\10-third-party
uv init --no-readme --name third-party-demo   # 仅首次
uv add requests numpy pandas matplotlib
uv run demo.py
```

预期输出：
- 打印 requests 演示结果（无网络则提示跳过）
- 打印 numpy/pandas 计算结果
- 在当前目录生成 `output.png`（折线/柱状/散点三合一图）

## 练习

见 [exercises.py](exercises.py)，按提示完成 4 个 TODO：
1. 用 numpy 实现矩阵乘法
2. 用 pandas 统计学生成绩（平均分、最高分、按班分组）
3. 用 matplotlib 画正弦曲线并保存
4. 写一个带异常处理 + 超时的 HTTP 客户端函数
