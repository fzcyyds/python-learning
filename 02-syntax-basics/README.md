# 课程 02 · 基础语法

本课程覆盖 Python 最核心的语法要素：变量、数据类型、运算符、字符串、f-string、输入输出、类型注解，以及数字边界。
学完之后你能读懂绝大多数 Python 代码，并写出结构清晰的小脚本。

## 学习目标

- 掌握变量赋值、多变量赋值与命名规则
- 认识 5 种基本数据类型并能在它们之间转换
- 熟练使用算术、比较、逻辑、赋值、成员、身份运算符
- 灵活运用字符串引号、转义、切片和常用方法
- 用 f-string 做对齐、填充、精度等格式化
- 理解 input/print 的 sep/end 参数
- 写出带类型注解的变量和函数
- 知道整数无上限、浮点有精度问题的原因和对策

## 知识点讲解

### 一、变量与赋值

Python 是动态类型语言，变量无需声明类型，赋值即创建。

```python
name = "Alice"          # 基本赋值
x, y, z = 1, 2, 3       # 多变量赋值
a = b = c = 0           # 链式赋值
x, y = y, x             # 交换变量（无需临时变量）
head, *tail = [1,2,3,4] # 星号解包：head=1, tail=[2,3,4]
```

**命名规则**：只能用字母、数字、下划线，不能以数字开头，不能是关键字，区分大小写。
约定：变量 `snake_case`，常量 `MAX_SIZE`，类 `MyClass`。

### 二、基本数据类型

| 类型 | 示例 | 说明 |
| ---- | ---- | ---- |
| `int` | `42`, `10**50` | 任意精度整数，无上限 |
| `float` | `3.14`, `1.5e3` | IEEE 754 双精度浮点 |
| `str` | `"你好"` | 不可变字符串 |
| `bool` | `True` / `False` | 是 int 的子类（True==1） |
| `NoneType` | `None` | 表示"无值" |

```python
type(42)            # <class 'int'>
isinstance(42, int) # True
```

### 三、类型转换

```python
int(3.9)      # 3（截断小数）
int("42")     # 42
float(5)      # 5.0
str(42)       # "42"
bool(0)       # False
bool("")      # False
bool([])      # False
bool(None)    # False
bool(1)       # True
```

口诀：**"空与零即假，其余皆为真"**。

### 四、运算符

```python
# 算术
7 / 2    # 3.5  除（总返回 float）
7 // 2   # 3    整除（向下取整）
7 % 2    # 1    取余
7 ** 2   # 49   幂

# 比较（返回 bool）
1 < 2 < 3        # True，链式比较

# 逻辑（短路求值，返回原值）
0 or "默认值"    # "默认值"（返回第一个真值）
3 and 7          # 7（都真时返回最后一个）

# 成员
3 in [1,2,3]            # True
"name" in {"name": 1}   # True（dict 检查 key）

# 身份
a is b   # 是否同一对象（比内存地址）
a is None # 与 None 比较一律用 is
```

> **is vs ==**：`is` 比身份（同一对象），`==` 比值。`[1,2] == [1,2]` 为 True，但 `[1,2] is [1,2]` 为 False。

### 五、字符串

```python
# 引号
'单引号'  "双引号"  '''三引号可跨行'''

# 转义与原始字符串
"换行\n制表\t"
r"C:\Users\name"     # 原始字符串，反斜杠不转义

# 拼接与重复
"Py" + "thon"        # "Python"
"ab" * 3             # "ababab"

# 索引与切片
s = "Python"
s[0]      # "P"
s[-1]     # "n"
s[0:3]    # "Pyt"
s[::2]    # "Pto" 步长 2
s[::-1]   # "nohtyP" 反转

# 常用方法
"  hi  ".strip()              # "hi"
"a,b,c".split(",")            # ["a","b","c"]
"-".join(["2026","06","30"])  # "2026-06-30"
"hello".replace("l","L")      # "heLLo"
"hello".upper() / .lower()
"hello".find("l")             # 2（找不到返回 -1）
"hello".startswith("he")      # True
"{}".format("a")              # 旧式格式化
```

### 六、f-string 格式化（推荐）

```python
name = "Alice"
score = 3.14159
f"你好，{name}"          # "你好，Alice"
f"{score:.2f}"          # "3.14"  保留 2 位小数

# 对齐与填充
f"{'hi':>10}"   # 右对齐宽 10
f"{'hi':<10}"   # 左对齐
f"{'hi':^10}"   # 居中
f"{42:0>5}"     # "00042" 用 0 左填充
f"{42:_^7}"     # "__42___" 用 _ 居中填充

# 百分比 / 千分位 / 科学计数
f"{0.875:.1%}"      # "87.5%"
f"{1234567:,}"      # "1,234,567"
f"{12345.678:e}"    # "1.234568e+04"

# 调试（Python 3.8+）
f"{name=}"      # "name='Alice'"
f"{name=!r}"    # "name='Alice'"（repr 形式）
```

### 七、输入输出

```python
# print 的 sep / end
print("a", "b", "c", sep="-")        # a-b-c
print("a", "b", "c", end="!\n")      # a b c!
print("2026", "06", "30", sep="")    # 20260630

# input 总是返回 str
age = input("年龄：")    # 字符串
age = int(input("年龄："))  # 需自行转换
```

### 八、类型注解基础

注解**不影响运行**，仅供阅读和静态检查工具（mypy / Pyright）使用。

```python
count: int = 10
price: float = 9.99
name: str = "Alice"
enabled: bool = True

def add(a: int, b: int) -> int:
    return a + b

add.__annotations__   # {'a': int, 'b': int, 'return': int}
```

### 九、数字边界

```python
import sys
sys.int_info              # 整数每个"数字位"用 30 位存储，无上限
10**50                    # 任意精度，不会溢出

0.1 + 0.2                 # 0.30000000000000004（不是 0.3！）
0.1 + 0.2 == 0.3          # False

# 正确比较浮点数
import math
math.isclose(0.1 + 0.2, 0.3)   # True

# 精确小数用 decimal
from decimal import Decimal
Decimal("0.1") + Decimal("0.2")   # Decimal('0.3')
```

## 运行方式

进入课程目录后：

```powershell
cd d:\python-learning\02-syntax-basics

# 运行示例（演示全部知识点）
uv run demo.py

# 运行练习（先填 TODO，再校验）
uv run exercises.py
```

> 这些脚本仅用标准库，`uv run` 会自动用托管的 Python 3.12 运行，无需任何额外依赖。

## 练习

见 [exercises.py](exercises.py)，共 5 题：

1. 摄氏度转华氏度（算术 + round）
2. 字符串反转（切片）
3. 简单计算器（分支 + 除零处理）
4. 格式化输出表格行（f-string 对齐）
5. 统计数字各位之和（算术循环）

按 TODO 提示完成，`uv run exercises.py` 全部 ✅ 即通过。
