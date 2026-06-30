# 课程 05 · 函数与模块

函数是组织代码的基本单位，模块是组织函数的基本单位。
本课程系统讲解 Python 函数定义、参数形式、lambda、高阶函数、闭包、作用域、装饰器基础，
以及模块/包的导入机制与类型注解。

## 学习目标

- 掌握函数定义、return、多返回值
- 掌握各种参数形式：位置/关键字/默认/`*args`/`**kwargs`/仅关键字(`*`)/仅位置(`/`)
- 掌握 lambda 表达式与典型用法
- 掌握高阶函数 map / filter / reduce / sorted(key=) / any / all
- 理解闭包、函数作为返回值、LEGB 作用域与 global/nonlocal
- 理解装饰器基础（@staticmethod/@classmethod 简介）
- 掌握模块导入：import / from...import / as / `__name__ == '__main__'`
- 理解包与 `__init__.py`
- 掌握类型注解（参数/返回值/Optional/Union）与文档字符串

## 知识点讲解

### 一、函数定义与返回值

```python
def add(a: int, b: int) -> int:
    """两数相加。"""
    return a + b

# 多返回值：本质是返回 tuple
def min_max(nums):
    return min(nums), max(nums)

lo, hi = min_max([3, 1, 4])   # 解包
```

### 二、参数形式（重点）

```python
# 1. 位置参数 + 关键字参数 + 默认参数
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"
greet("Alice")                    # 位置
greet(name="Bob", greeting="Hi")  # 关键字

# 2. 可变位置参数 *args -> 收集成 tuple
def sum_all(*args):
    return sum(args)
sum_all(1, 2, 3, 4)

# 3. 可变关键字参数 **kwargs -> 收集成 dict
def show(**kwargs):
    for k, v in kwargs.items():
        print(k, v)
show(name="Carol", age=20)

# 4. 仅关键字参数：* 之后的参数必须用关键字
def create_user(name, *, age, active=True): ...
create_user("Dave", age=30)       # ✅
# create_user("Dave", 30)         # ❌ TypeError

# 5. 仅位置参数：/ 之前的参数必须用位置（3.8+）
def power(base, exp, /): ...
power(2, 10)                      # ✅
# power(base=2, exp=10)           # ❌ TypeError

# 6. 组合：仅位置 / 普通 / 仅关键字
def f(a, /, b, *, c): ...
f(1, 2, c=3)
```

### 三、lambda 表达式

匿名函数，适合简单一次性场景，常作 `key` 参数：

```python
square = lambda x: x * x
sorted(points, key=lambda p: p[1])   # 按第二个元素排序
```

### 四、高阶函数

```python
from functools import reduce

nums = [1, 2, 3, 4, 5]
list(map(lambda x: x * x, nums))         # [1, 4, 9, 16, 25]
list(filter(lambda x: x % 2 == 0, nums)) # [2, 4]
reduce(lambda a, b: a * b, nums)         # 120 累乘
sorted(words, key=len)                   # 按长度排序
any(x > 4 for x in nums)                 # True 任一满足
all(x > 0 for x in nums)                 # True 全部满足
```

### 五、闭包与函数作为返回值

闭包 = 内层函数 + 它引用的外层变量。外层变量被“封闭”在内层函数中。

```python
def make_counter(start=0):
    count = start
    def counter():
        nonlocal count      # 修改外层变量
        count += 1
        return count
    return counter          # 返回函数

c = make_counter()
c(); c(); c()   # 1, 2, 3
```

### 六、作用域 LEGB 与 global / nonlocal

查找顺序：**L**ocal → **E**nclosing → **G**lobal → **B**uilt-in。

```python
G = "全局"

def outer():
    E = "外层"
    def inner():
        L = "局部"
        print(L, E, G, len)   # 依次从 L/E/G/B 找到
    inner()

# global：在函数内修改全局变量
def set_global():
    global G
    G = "改了"

# nonlocal：在内层函数修改外层（非全局）变量，见闭包示例
```

### 七、装饰器基础

装饰器是“接收函数、返回新函数”的函数，用 `@` 语法应用：

```python
def log_call(func):
    def wrapper(*args, **kwargs):
        print(f"调用 {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@log_call
def multiply(a, b):
    return a * b
multiply(3, 4)   # 等价于 log_call(multiply)(3, 4)
```

`@staticmethod` / `@classmethod` 用于类中（深入在课程 06/08）：

```python
class MathUtil:
    @staticmethod
    def add(a, b): return a + b      # 不需要 self/cls

    @classmethod
    def pi(cls): return 3.14159      # 接收 cls
```

### 八、模块导入

```python
import math                       # 导入整个模块
math.pi

from math import sqrt, ceil       # 导入具体名称
sqrt(2)

import statistics as st           # 起别名
st.mean([1, 2, 3])

# __name__ == '__main__'：直接运行才为 True
if __name__ == "__main__":
    main()        # 被导入时不执行，避免副作用
```

### 九、包（package）与 __init__.py

包就是“包含 `__init__.py` 的目录”，用于组织多个模块：

```
mypkg/
├── __init__.py        # 标记为包；可空，也可做包级初始化
├── math_tools.py
└── io_tools/
    └── __init__.py
```

```python
import mypkg                        # 导入包
from mypkg import math_tools        # 导入子模块
from mypkg.math_tools import add    # 导入子模块内的函数
```

> Python 3.3+ 支持“命名空间包”（无 `__init__.py` 也能导入），但传统包仍建议保留 `__init__.py`。

### 十、类型注解与文档字符串

```python
from typing import Optional, Union

def find_first(nums: list[int], target: int) -> Optional[int]:
    """返回 target 首次出现的索引，找不到返回 None。

    Args:
        nums: 整数列表。
        target: 目标值。

    Returns:
        索引或 None。
    """
    for i, n in enumerate(nums):
        if n == target:
            return i
    return None

# Union：多种类型之一（3.10+ 也可写 int | str）
def to_str(x: Union[int, str]) -> str:
    return str(x)
```

类型注解**不影响运行**，但能被 IDE / mypy 检查，文档字符串通过 `__doc__` 访问。

## 运行方式

```powershell
cd d:\python-learning\05-functions-modules
uv run demo.py          # 运行示例
uv run exercises.py     # 运行练习（先填 TODO）
```

## 练习

见 [exercises.py](exercises.py)，包含 6 个练习：
1. 可变参数求和（*args + 仅关键字参数）
2. 用 lambda 排序（sorted + key）
3. 闭包做累加器（nonlocal）
4. 高阶函数 map / filter / reduce
5. 模块导入实践（math + statistics）
6. 带类型注解与文档字符串的函数

每个练习都有 `assert` 自动校验，未完成时给出友好提示。
