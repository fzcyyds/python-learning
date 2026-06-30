# 课程 09 · 常用标准库

Python "自带电池"——标准库覆盖了大多数日常任务。本课程用"小工具集"把最常用的标准库串起来实战。

## 学习目标

掌握以下标准库的常见用法（每个库 1-2 个实用示例）：

- `os` / `sys` / `pathlib`：环境、路径、解释器信息
- `math` / `random`：数学函数、随机数
- `datetime`：日期时间、格式化、时区
- `json`：序列化、中文处理
- `re`：正则表达式
- `collections`：Counter / defaultdict / deque / namedtuple
- `itertools` / `functools`：迭代工具、函数工具
- `typing`：类型注解
- `logging` / `argparse`：日志、命令行参数
- `shutil` / `tempfile`：文件/目录操作、临时文件

## 一、os / sys / pathlib

```python
import os, sys
from pathlib import Path

# os：环境变量、路径
os.getenv("USERNAME")              # 读环境变量
os.pathsep                         # 路径分隔符 (; on Windows)

# sys：解释器信息
sys.platform                       # 'win32' / 'linux' / 'darwin'
sys.argv                           # 命令行参数列表
sys.path                           # 模块搜索路径
sys.modules                        # 已加载模块字典

# pathlib：面向对象的路径操作（推荐替代 os.path）
p = Path("demo.py")
p.exists(), p.suffix, p.stem       # True, '.py', 'demo'
p.resolve()                        # 绝对路径
Path("a") / "b" / "c.txt"          # 路径拼接：a\b\c.txt
```

## 二、math / random

```python
import math, random

# math
math.ceil(2.3)     # 3   向上取整
math.floor(2.7)    # 2   向下取整
math.sqrt(16)      # 4.0
math.log(math.e)   # 1.0
math.pi, math.e    # 3.141592..., 2.718281...
math.factorial(5)  # 120
math.gcd(12, 8)    # 4

# random
random.seed(42)             # 设种子可复现
random.random()             # [0.0, 1.0)
random.randint(1, 100)      # 含两端整数
random.choice([1,2,3])      # 随机选一个
random.sample(range(10), 3) # 不重复抽样
nums = [1,2,3]; random.shuffle(nums)  # 原地打乱
```

## 三、datetime

```python
import datetime as dt

now = dt.datetime.now()
now.strftime("%Y-%m-%d %H:%M:%S")          # 格式化
dt.datetime.strptime("2024-12-25", "%Y-%m-%d")  # 解析
now + dt.timedelta(days=100)               # 时间差

# 时区
tz_bj = dt.timezone(dt.timedelta(hours=8))
dt.datetime.now(tz_bj)
```

常用格式符：`%Y` 年、`%m` 月、`%d` 日、`%H` 时、`%M` 分、`%S` 秒。

## 四、json

```python
import json

# 对象 <-> 字符串
s = json.dumps({"用户": "张三"}, ensure_ascii=False)  # ensure_ascii=False 保留中文
obj = json.loads(s)

# 对象 <-> 文件
with open("a.json", "w", encoding="utf-8") as f:
    json.dump(obj, f, ensure_ascii=False, indent=2)
with open("a.json", encoding="utf-8") as f:
    obj = json.load(f)
```

> 读写 JSON 文件务必指定 `encoding="utf-8"`，避免 Windows 默认 GBK 把中文写乱。

## 五、re 正则表达式

```python
import re

re.match(r"\d+", "123abc")     # 从开头匹配
re.search(r"\d+", "abc123")    # 搜索任意位置
re.findall(r"\d+", "a1b22c333")# 找全部 → ['1','22','333']
re.sub(r"\d+", "#", "a1b22")   # 替换 → 'a#b#'
re.split(r"[,，]+", "a,b，c")   # 切分 → ['a','b','c']

# 分组
m = re.match(r"(\w+)-(\d+)", "order-2024")
m.group(1), m.group(2)         # 'order', '2024'
```

常用模式速查：

| 用途 | 模式 |
| ---- | ---- |
| 邮箱 | `[\w.+-]+@[\w-]+\.[\w.-]+` |
| 手机号 | `1[3-9]\d{9}` |
| URL | `https?://[\w./?-]+` |
| IPv4 | `\d{1,3}(\.\d{1,3}){3}` |

## 六、collections

```python
from collections import Counter, defaultdict, deque, namedtuple

# Counter：计数
Counter("aabbccc").most_common(2)   # [('c',3),('a',2)]

# defaultdict：缺失键自动建默认值
dd = defaultdict(list)
dd["a"].append(1)                   # 不用先 dd["a"] = []

# deque：双端队列，头尾 O(1)
dq = deque([1,2,3], maxlen=5)
dq.appendleft(0); dq.append(4)

# namedtuple：带字段名的轻量元组
Point = namedtuple("Point", ["x","y"])
p = Point(3, 4)
```

## 七、itertools / functools

```python
import itertools, functools

# itertools
itertools.chain([1,2], [3,4])              # 串联
itertools.islice(itertools.count(10,2), 5) # 截断无限迭代器
itertools.groupby(sorted(data, key=...), key=...)  # 分组（需先排序）
itertools.combinations("ABC", 2)           # 组合
itertools.product("AB", "12")              # 笛卡尔积

# functools
@functools.lru_cache(maxsize=None)
def fib(n): return n if n<2 else fib(n-1)+fib(n-2)

functools.partial(int, base=2)   # 固定参数，生成新函数
```

## 八、typing 类型注解

```python
from typing import Optional, Union, List, Dict, Tuple, Callable, Any, TypeVar

def first(xs: List[int]) -> Optional[int]:        # Optional[int] = Union[int, None]
    return xs[0] if xs else None

def double(x: Union[int, str]) -> Any:            # 多种类型 / 任意类型
    return x * 2

pair: Tuple[int, str] = (1, "hi")                 # 固定长度异构
scores: Dict[str, int] = {"a": 90}
def apply(fn: Callable[[int], int], x: int) -> int: return fn(x)

T = TypeVar("T")                                   # 泛型
def first_t(xs: List[T]) -> T: return xs[0]
```

## 九、logging 日志

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-7s | %(message)s",
    datefmt="%H:%M:%S",
)
logging.debug("调试")      # 默认不输出（低于 INFO）
logging.info("信息")
logging.warning("警告")
logging.error("错误")
```

日志级别从低到高：`DEBUG < INFO < WARNING < ERROR < CRITICAL`。

## 十、argparse 命令行参数

```python
import argparse

p = argparse.ArgumentParser(description="小工具")
p.add_argument("--name", default="同学", help="姓名")
p.add_argument("--count", type=int, default=1, help="次数")
p.add_argument("--verbose", "-v", action="store_true", help="详细模式")
args = p.parse_args()
print(args.name, args.count, args.verbose)
```

运行：`uv run demo.py --name 张三 --count 3 -v`

## 十一、shutil / tempfile

```python
import shutil, tempfile
from pathlib import Path

shutil.copy("a.txt", "b.txt")          # 复制文件
shutil.copytree("src", "dst")          # 递归复制目录
shutil.rmtree("dst")                   # 递归删除目录

# 临时文件（关闭后自动删除）
with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", suffix=".txt", delete=False) as f:
    f.write("hello")
    tmp_path = f.name

tmp_dir = tempfile.mkdtemp()           # 临时目录（需手动清理）
```

## 运行方式

```powershell
cd d:\python-learning\09-stdlib
uv run demo.py                       # 默认参数运行
uv run demo.py --name 小明 --code-len 8 -v   # 自定义参数
uv run exercises.py                  # 运行练习（先填 TODO）
```

## 练习

见 [exercises.py](exercises.py)，共 4 题：

1. 写一个命令行口令生成器 `generate_password`
2. 解析日志统计 IP `count_ips`（用 re + Counter）
3. 用 re 校验 18 位身份证号 `is_valid_id_card`
4. 用 datetime 计算工作日 `count_workdays`
