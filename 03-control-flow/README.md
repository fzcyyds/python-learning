# 课程 03 · 流程控制

本课程覆盖 Python 控制程序执行流的全部语法：分支、循环、跳转、结构化模式匹配、推导式。
学完之后你能写出有判断、有循环、能处理复杂逻辑的实用脚本。

## 学习目标

- 用 if/elif/else 和三元表达式做条件分支
- 熟练用 for 遍历 range/list/str/dict/enumerate/zip
- 用 while 写条件循环，理解与 for 的取舍
- 掌握 break/continue/pass 和循环的 else 子句
- 用 match-case 做结构化模式匹配（字面量、解构、守卫）
- 用推导式简洁地生成列表/字典/集合/生成器
- 理解 range() 的三种参数形式和惰性特性

## 知识点讲解

### 一、if / elif / else 分支

```python
score = 76
if score >= 90:
    grade = "优秀"
elif score >= 80:
    grade = "良好"
elif score >= 60:
    grade = "及格"
else:
    grade = "不及格"
```

要点：`elif` 串联多条件，只匹配第一个为真的分支；`else` 可省略；用缩进（4 空格）表示代码块。

### 二、条件表达式（三元）

```python
# 语法：结果1 if 条件 else 结果2
status = "成年" if age >= 18 else "未成年"

# 给默认值
display = name if name else "匿名"

# 可嵌套但不推荐写太深
label = "优" if s >= 90 else "良" if s >= 80 else "中" if s >= 60 else "差"
```

### 三、for 循环

```python
# range
for i in range(5): ...          # 0,1,2,3,4

# list / str
for x in [1,2,3]: ...
for ch in "abc": ...

# dict
for k in d: ...                 # 默认遍历 key
for k, v in d.items(): ...      # 同时取 key 和 value

# enumerate：带索引
for i, x in enumerate(["a","b"]): ...           # (0,"a"),(1,"b")
for i, x in enumerate(["a","b"], start=1): ...  # 索引从 1 开始

# zip：并行遍历
for name, age in zip(["A","B"], [18,20]): ...   # ("A",18),("B",20)
# zip 以最短的序列为准
```

### 四、while 循环

```python
n = 0
while n < 3:
    print(n)
    n += 1               # 必须改变条件，否则死循环

# 累加
total, i = 0, 1
while i <= 100:
    total += i
    i += 1
```

> 真实场景常配合 `input()` 让用户反复输入，如猜数字游戏。

### 五、break / continue / pass / else

```python
# break：跳出整个循环
for i in range(10):
    if i == 5:
        break       # 到 5 就停

# continue：跳过本次，进入下一次
for i in range(5):
    if i % 2 == 0:
        continue    # 偶数跳过
    print(i)        # 只打印 1, 3

# pass：空语句占位（语法需要但啥都不做）
if x > 0:
    pass            # 先占位，以后再写

# for-else：循环正常结束（没被 break）才执行 else
for i in [1,2,3]:
    if i == 5:
        break
else:
    print("没找到 5")   # 会执行（没 break）

# while-else 同理
```

> **else 子句的本质**：循环"自然耗尽"时执行；被 `break` 中断时不执行。常用于"查找"场景——找到就 break，没找到走 else。

### 六、match-case 结构化模式匹配（Python 3.10+）

```python
# 6.1 字面量匹配
match code:
    case 200: return "OK"
    case 404: return "Not Found"
    case _:    return "Unknown"      # _ 是通配符（default）

# 6.2 解构序列
match point:
    case (0, 0):       return "原点"
    case (0, y):       return f"y 轴 y={y}"
    case (x, 0):       return f"x 轴 x={x}"
    case (x, y):       return f"点 ({x},{y})"

# 6.3 解构列表（星号收尾）
match items:
    case []:               return "空"
    case [x]:              return f"单元素 {x}"
    case [first, *rest]:   return f"首={first} 余={rest}"

# 6.4 守卫 if
match n:
    case x if x < 0:    return "负数"
    case x if x == 0:   return "零"
    case _:              return "正数"

# 6.5 解构字典
match cmd:
    case {"action": "quit"}:                  return "退出"
    case {"action": "move", "direction": d}:  return f"向 {d} 移动"
    case {"action": a}:                       return f"未知 {a}"
```

### 七、推导式

```python
# 列表推导式 [表达式 for 变量 in 可迭代 if 条件]
squares = [x*x for x in range(5)]          # [0,1,4,9,16]
evens   = [x for x in range(10) if x%2==0] # [0,2,4,6,8]
pairs   = [(x,y) for x in range(2) for y in range(2)]  # 双重循环

# 字典推导式 {k: v for ...}
square_map = {x: x*x for x in range(5)}
flipped = {v: k for k, v in {"a":1}.items()}   # {1: "a"}

# 集合推导式 {表达式 for ...}
chars = {ch for ch in "hello"}    # {'h','e','l','o'}

# 生成器表达式 (表达式 for ...)  —— 惰性，省内存
gen = (x*x for x in range(5))     # 是生成器对象，不立即计算
total = sum(x*x for x in range(5)) # 直接传给 sum，无需先建列表
```

| 形式 | 语法 | 结果类型 |
| ---- | ---- | ---- |
| 列表 | `[... for ...]` | list |
| 字典 | `{k:v for ...}` | dict |
| 集合 | `{... for ...}` | set |
| 生成器 | `(... for ...)` | generator |

### 八、嵌套循环与 break 配合 else

```python
# 九九乘法表
for i in range(1, 10):
    for j in range(1, i+1):
        print(f"{j}×{i}={i*j}", end=" ")
    print()

# FizzBuzz
for n in range(1, 16):
    if n % 15 == 0:   print("FizzBuzz")
    elif n % 3 == 0:  print("Fizz")
    elif n % 5 == 0:  print("Buzz")
    else:             print(n)

# 判断质数：嵌套循环 + for-else
for num in range(2, 11):
    for div in range(2, num):
        if num % div == 0:
            break          # 找到因子，不是质数
    else:
        print(num, "是质数")  # 内层没 break -> 是质数
```

### 九、range() 的三种参数形式

```python
range(5)          # [0,1,2,3,4]           单参数：stop
range(2, 6)       # [2,3,4,5]             双参数：start, stop
range(1, 10, 2)   # [1,3,5,7,9]           三参数：start, stop, step
range(5, 0, -1)   # [5,4,3,2,1]           负步长：倒序

# range 是惰性对象，不占内存
range(10)         # range(0, 10)，不是列表
list(range(5))    # 转 list 才生成
```

## 运行方式

进入课程目录后：

```powershell
cd d:\python-learning\03-control-flow

# 运行示例（演示全部知识点）
uv run demo.py

# 运行练习（先填 TODO，再校验）
uv run exercises.py
```

> 这些脚本仅用标准库，`uv run` 会自动用托管的 Python 3.12 运行，无需任何额外依赖。
> match-case 需要 Python 3.10+，本课程环境为 3.12.13，完全支持。

## 练习

见 [exercises.py](exercises.py)，共 5 题：

1. 判断闰年（if/算术）
2. 打印菱形（嵌套循环 + 字符串居中）
3. 统计字符频率（字典推导式）
4. 简易菜单 match-case（结构化模式匹配）
5. 求小于 n 的质数（嵌套循环 + for-else）

按 TODO 提示完成，`uv run exercises.py` 全部 ✅ 即通过。
