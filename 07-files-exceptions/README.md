# 课程 07 · 文件与异常

真实程序几乎都要和"外部世界"打交道：读写文件、解析配置、处理用户输入。这些操作随时可能失败——文件不存在、磁盘满、网络断、数据格式错。Python 用 **文件 I/O** 处理输入输出，用 **异常机制** 处理运行时错误。本课程覆盖文件读写、`pathlib`、`os.path`、编码、CSV/JSON、异常体系、`try/except/else/finally`、自定义异常、上下文管理器等内容。

## 学习目标

- 掌握 `open()` 各种模式（r/w/a/x/b/t/+）与读写方法
- 用 `with` 上下文管理器安全操作文件（文本与二进制）
- 用 `pathlib.Path` 现代化处理路径
- 对比 `os` / `os.path` 与 `pathlib`
- 理解编码问题，正确使用 `encoding='utf-8'` 与 `errors` 参数
- 用 `csv` 模块读写 CSV
- 用 `json` 模块读写 JSON
- 理解异常层级（BaseException / Exception）
- 用 `try/except/else/finally`、捕获多种异常、`as` 取对象、`raise from` 异常链
- 编写自定义异常类
- 用 `raise` 主动抛出异常
- 实现 `__enter__/__exit__` 与 `contextlib.contextmanager`

## 一、文件读写基础

`open(file, mode)` 打开文件，返回文件对象。常用模式：

| 模式 | 含义 | 文件不存在时 |
| ---- | ---- | ------------ |
| `r` | 只读（默认） | 报错 `FileNotFoundError` |
| `w` | 只写（覆盖） | 创建 |
| `a` | 追加 | 创建 |
| `x` | 独占创建 | 已存在则报错 `FileExistsError` |
| `b` | 二进制模式（与上面组合，如 `rb`/`wb`） | — |
| `t` | 文本模式（默认，与上面组合，如 `rt`） | — |
| `+` | 读写（如 `r+`/`w+`） | — |

```python
# 写
f = open("hello.txt", "w", encoding="utf-8")
f.write("你好\n")
f.write("世界\n")
f.close()  # 必须关闭，否则数据可能没刷盘

# 读
f = open("hello.txt", "r", encoding="utf-8")
print(f.read())     # 一次读完
f.close()
```

读写方法：
- `read(size=-1)`：读全部或前 size 字符/字节
- `readline()`：读一行（含 `\n`）
- `readlines()`：读所有行，返回 list
- `write(s)`：写字符串，返回写入字符数
- `writelines(seq)`：把序列逐项写入（**不会自动加换行**）

## 二、with 上下文管理器

手动 `open` + `close` 容易忘关，异常时更易泄漏。`with` 语句保证资源自动释放。

```python
# 文本
with open("hello.txt", "r", encoding="utf-8") as f:
    for line in f:        # 逐行迭代，内存友好
        print(line.rstrip())

# 二进制（图片、压缩包等）
with open("logo.png", "rb") as f:
    data = f.read()       # bytes
with open("copy.png", "wb") as f:
    f.write(data)
```

> 经验法则：**永远用 `with` 操作文件**，不要手动 `close`。

## 三、pathlib：现代化的路径处理

`pathlib.Path` 是面向对象的路径 API，比 `os.path` 更直观，**推荐首选**。

```python
from pathlib import Path

p = Path("data") / "info.txt"     # / 运算符拼接路径
p = Path("data/info.txt")

p.exists()      # 是否存在
p.name          # info.txt  文件名
p.stem          # info      不含扩展名
p.suffix        # .txt      扩展名
p.parent        # data      父目录
p.parents[0]    # data
p.absolute()    # 绝对路径

p.read_text(encoding="utf-8")     # 一次性读文本
p.write_text("hi", encoding="utf-8")  # 一次性写文本
p.read_bytes()                    # 读字节
p.write_bytes(b"\x00\x01")        # 写字节

Path("data").mkdir(parents=True, exist_ok=True)  # 建目录

for f in Path(".").iterdir():     # 列出当前目录所有项
    print(f)
for f in Path(".").glob("*.py"):  # 通配
    print(f)
for f in Path(".").rglob("*.py"): # 递归通配
    print(f)
```

## 四、os 与 os.path（对比 pathlib）

```python
import os
import os.path

os.getcwd()                       # 当前工作目录
os.chdir("data")                  # 切换目录
os.listdir(".")                   # 列出目录（返回 list[str]）
os.path.join("data", "a.txt")     # 拼接（跨平台）
os.path.exists("a.txt")
os.path.isfile("a.txt")
os.path.isdir("data")
os.path.basename("data/a.txt")    # a.txt
os.path.dirname("data/a.txt")     # data
os.path.split("data/a.txt")       # ('data', 'a.txt')
os.path.splitext("a.txt")         # ('a', '.txt')
```

| 功能 | os.path | pathlib |
| ---- | ------- | ------- |
| 拼接 | `os.path.join(a, b)` | `Path(a) / b` |
| 文件名 | `os.path.basename(p)` | `Path(p).name` |
| 扩展名 | `os.path.splitext(p)[1]` | `Path(p).suffix` |
| 存在 | `os.path.exists(p)` | `Path(p).exists()` |
| 列目录 | `os.listdir(d)` | `Path(d).iterdir()` |

> 新代码优先用 `pathlib`，`os` 仍用于环境变量、进程等非路径场景。

## 五、编码问题

文本文件本质是字节流，"编码"决定字节如何映射成字符。Windows 中文控制台默认 **GBK**，而现代文本多用 **UTF-8**，不指定编码就会乱码或报 `UnicodeDecodeError`。

```python
# ❌ 危险：依赖系统默认编码（Windows 是 GBK）
open("a.txt").read()

# ✅ 推荐：显式指定 UTF-8
open("a.txt", encoding="utf-8").read()

# errors 参数控制遇到解码错误怎么办
open("a.txt", encoding="utf-8", errors="strict")   # 默认：抛异常
open("a.txt", encoding="utf-8", errors="replace")  # 替换成 �
open("a.txt", encoding="utf-8", errors="ignore")   # 忽略
```

> 跨平台脚本一律写 `encoding="utf-8"`，别让 Python 猜。

## 六、CSV 读写

```python
import csv

# 写
with open("users.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["name", "age"])
    w.writerows([["Alice", 30], ["Bob", 25]])

# 读
with open("users.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    for row in reader:
        print(row)  # ['Alice', '30']

# DictReader / DictWriter（按字段名访问）
with open("users.csv", "r", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        print(row["name"], row["age"])
```

> `newline=""` 是 Windows 上写 CSV 的必要参数，避免多出空行。

## 七、JSON 读写

```python
import json

data = {"name": "小明", "scores": [90, 85, 88]}

# 序列化到字符串
s = json.dumps(data, ensure_ascii=False, indent=2)
# 写文件
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# 从字符串解析
obj = json.loads(s)
# 读文件
with open("data.json", "r", encoding="utf-8") as f:
    obj = json.load(f)
```

- `ensure_ascii=False`：保留中文，否则会被转成 `\uXXXX`
- `indent=2`：美化缩进
- `dumps`/`loads` 操作字符串，`dump`/`load` 操作文件

## 八、异常体系

所有异常继承自 `BaseException`，**我们一般只捕获 `Exception`**（不要捕获 `SystemExit`/`KeyboardInterrupt` 等系统级异常）。

```
BaseException
├── SystemExit              # sys.exit()
├── KeyboardInterrupt       # Ctrl+C
└── Exception               # ← 业务代码捕获这层
    ├── ValueError
    ├── TypeError
    ├── KeyError
    ├── IndexError
    ├── FileNotFoundError
    ├── ZeroDivisionError
    └── ...
```

## 九、try / except / else / finally

```python
try:
    n = int(input("输入数字: "))
    result = 10 / n
except ValueError:
    print("不是数字")
except ZeroDivisionError as e:    # as 取异常对象
    print(f"除零: {e}")
else:
    print(f"结果 = {result}")     # try 没异常时才执行
finally:
    print("无论如何都执行")        # 总会执行（清理资源）
```

- `else`：try 块**没有抛异常**时执行，适合放"依赖 try 成功"的代码
- `finally`：无论是否异常都执行，常用于关闭资源

**捕获多种异常**：

```python
try:
    ...
except (ValueError, TypeError) as e:
    print(e)
```

**异常链 `raise from`**：把一个异常包装成另一个，保留原始原因。

```python
try:
    data = json.loads(text)
except json.JSONDecodeError as e:
    raise ValueError("配置文件格式错误") from e
```

## 十、自定义异常类

自定义异常继承 `Exception`（不要继承 `BaseException`）。命名通常以 `Error` 结尾。

```python
class InvalidScoreError(ValueError):
    """分数非法。"""
    def __init__(self, score: int, message: str = "分数必须在 0~100") -> None:
        self.score = score
        super().__init__(f"{message}: 得到 {score}")

def set_score(score: int) -> None:
    if not 0 <= score <= 100:
        raise InvalidScoreError(score)
    ...

# 捕获自定义异常
try:
    set_score(150)
except InvalidScoreError as e:
    print(e, "| 分数:", e.score)
```

## 十一、上下文管理器协议

`with` 语句背后调用对象的 `__enter__` 和 `__exit__`。自定义类可实现这两个方法成为上下文管理器。

```python
class MyResource:
    def __enter__(self):
        print("获取资源")
        return self
    def __exit__(self, exc_type, exc, tb):
        print("释放资源")
        # 返回 True 会吞掉异常；返回 None/False 会向上抛
        return None

with MyResource() as r:
    print("使用资源")
```

**`contextlib.contextmanager`**：用生成器函数简化上下文管理器编写。

```python
from contextlib import contextmanager
import time

@contextmanager
def timer(name: str):
    start = time.perf_counter()
    try:
        yield  # yield 之前相当于 __enter__，之后相当于 __exit__
    finally:
        print(f"[{name}] 耗时 {time.perf_counter() - start:.4f}s")

with timer("计算"):
    total = sum(range(1000000))
```

## 十二、主动抛出 raise

```python
raise ValueError("不允许负数")
raise ValueError("不允许负数") from original_error  # 带原因
```

## 运行方式

```powershell
cd d:\python-learning\07-files-exceptions
uv run demo.py
```

## 练习

见 [exercises.py](exercises.py)，按提示完成 TODO。练习包括：
1. 统计文件行数与单词数
2. 实现安全的配置读取函数
3. 自定义 `InvalidScoreError` 并使用
4. 用 `contextmanager` 实现目录切换
