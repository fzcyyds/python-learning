# 演示 · uv 的工程隔离是怎么体现的

本目录用**两个装了同一包不同版本的小工程**，直观演示 uv 的环境隔离。

## 实验设置

| 工程 | 装的包 | 实际安装结果 |
| ---- | ------ | ------------ |
| [proj-a](proj-a) | `requests==2.31.0` | requests 2.31.0 |
| [proj-b](proj-b) | `requests==2.32.0` | requests 2.32.0 |
| [../10-third-party](../10-third-party) | `requests`(未固定) + numpy/pandas/matplotlib | requests 2.34.2 + 一堆数据科学库 |

三个工程里 `requests` 是**三个不同版本**，互不冲突——这就是隔离。

## 核心结论：隔离的是"依赖包"，不是"Python 解释器"

看每个工程 `.venv/pyvenv.cfg` 的第一行：

```ini
home = C:\Users\fzcyyds\AppData\Roaming\uv\python\cpython-3.12-windows-x86_64-none
```

**三个工程的 `home` 完全一样**——它们共享同一份全局托管的 Python 解释器（cpython-3.12.13）。
但每个工程目录下有自己的 `.venv/`，装着各自的第三方包，彼此看不见。

```
全局（共享，只一份）          各工程（隔离，每工程一份）
─────────────────────         ─────────────────────────
%APPDATA%\uv\python\          proj-a\.venv\   ← requests 2.31.0
  cpython-3.12.13\   ──┐      proj-b\.venv\   ← requests 2.32.0
                       │      10-third-party\.venv\ ← requests 2.34.2 + numpy...
                       └────── 都基于这个解释器建 venv
```

关键开关在 `pyvenv.cfg` 里：

```ini
include-system-site-packages = false   ← 不继承全局包，隔离的根源
```

## 隔离什么时候才生效？

**只有项目化后**（工程目录里有 `.venv/`）才隔离。对比：

| 工程 | 有 .venv? | 隔离? | 原因 |
| ---- | --------- | ----- | ---- |
| `01-uv-env` | ❌ | ❌ | 只 `uv run demo.py` 跑单文件，没建 venv，直接用全局 Python |
| `proj-a` | ✅ | ✅ | `uv venv` 建了独立 .venv |
| `10-third-party` | ✅ | ✅ | `uv init` + `uv add` 自动建了 .venv |

> 所以"01-uv-env 没有配置文件"不是 uv 没隔离，而是**那个工程根本没项目化**——它只是个单文件脚本，用全局 Python 直接跑就够了。

## 省空间的秘诀：硬链接

虽然每个 `.venv` 都装了一份包，但 uv 用**硬链接（hardlink）**把 `.venv` 里的文件指向全局缓存 `%LOCALAPPDATA%\uv\cache`：
- 同一个包的同一个文件，磁盘上只存一份
- 多个 `.venv` "看起来"都装了它，实际是同一个 inode 的多个硬链接
- 结果：**既隔离，又几乎不额外占空间**

查看缓存大小：

```powershell
uv cache dir      # C:\Users\fzcyyds\AppData\Local\uv\cache
uv cache clean    # 清理缓存
```

## 自己验证一遍

```powershell
# 进 proj-a，看它的包和版本
cd d:\python-learning\99-isolation-demo\proj-a
uv pip list                       # requests 2.31.0

# 进 proj-b，对比
cd d:\python-learning\99-isolation-demo\proj-b
uv pip list                       # requests 2.32.0  ← 不同版本，互不影响

# 看两个 venv 是不是基于同一个 Python
Get-Content proj-a\.venv\pyvenv.cfg   # home = ...\cpython-3.12-...
Get-Content proj-b\.venv\pyvenv.cfg   # home = ...\cpython-3.12-...  ← 一样
```

## 一句话总结

> uv 的隔离 = **Python 解释器全局共享一份** + **每个工程的第三方包放在各自的 `.venv/` 里互不可见** + **用硬链接从全局缓存复用文件省空间**。
> 触发隔离的前提：工程目录里有 `.venv/`（由 `uv venv` / `uv init` / `uv add` / `uv sync` 创建）。
