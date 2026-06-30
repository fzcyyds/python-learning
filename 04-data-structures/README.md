# 课程 04 · 数据结构：list / tuple / dict / set 与 collections

Python 内置了四种核心数据结构，加上 `collections` 模块的增强工具，几乎能覆盖日常 90% 的数据组织需求。
本课程系统讲解它们的用法、性能特点与适用场景。

## 学习目标

- 掌握 list 的增删改查、切片、排序、列表解析
- 掌握 tuple 的创建、解包、不可变性与 namedtuple
- 掌握 dict 的访问、get/setdefault/update、推导式、合并运算符
- 掌握 set 的集合运算（交集/并集/差集/对称差）与去重
- 理解 frozenset、嵌套数据结构
- 熟练使用 collections 的 Counter / defaultdict / deque / OrderedDict / namedtuple / ChainMap
- 分清浅拷贝与深拷贝，理解可变/不可变类型作为 dict key 的限制

## 知识点讲解

### 一、列表 list

有序、可变、允许重复元素，最常用的“容器”。

```python
nums = [1, 2, 3, 4, 5]

# 索引与切片
nums[0]        # 1
nums[-1]       # 5（负索引）
nums[1:3]      # [2, 3]
nums[::-1]     # [5, 4, 3, 2, 1] 反转

# 增删改
nums.append(6)         # 末尾追加
nums.insert(0, 0)      # 指定位置插入
nums.extend([7, 8])    # 批量追加
nums.remove(8)         # 按值删（首个匹配）
nums.pop()             # 弹出末尾
del nums[0]            # 按索引删

# 排序
nums.sort()            # 原地升序
sorted(nums)           # 返回新列表，原列表不变
nums.sort(reverse=True, key=abs)  # 按 key 排序

# 查找
nums.index(3)          # 返回第一个匹配的索引
nums.count(3)          # 计数
3 in nums              # 成员判断

# 列表解析
squares = [x*x for x in range(5)]
evens = [x for x in range(10) if x % 2 == 0]
```

**浅拷贝**：`list.copy()` / `list[:]` / `list.copy()` 只复制外层，内层对象仍共享引用。

### 二、元组 tuple

有序、**不可变**、允许重复。常用于固定结构、函数多返回值、字典 key。

```python
t = (1, 2, 3)
single = (42,)         # 单元素元组必须带逗号！
no_paren = 1, 2, 3     # 括号可省略

# 解包
x, y, z = t
a, *rest = (1, 2, 3, 4)  # a=1, rest=[2,3,4]

# namedtuple：具名元组
from collections import namedtuple
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
p.x, p.y               # 像属性一样访问
```

### 三、字典 dict

键值对、3.7+ 保持插入顺序、键必须可哈希。

```python
d = {"name": "Alice", "age": 18}

# 访问
d["name"]              # KeyError 如果不存在
d.get("age")           # 不存在返回 None
d.get("x", -1)         # 不存在返回默认值 -1

# 增删改
d["city"] = "Beijing"  # 新增/修改
d.update({"age": 20})  # 批量更新
d.setdefault("score", 100)  # 键不存在才设置
del d["city"]          # 删除键
d.pop("age")           # 弹出键

# 遍历
d.keys(), d.values(), d.items()

# 字典推导式
sq = {x: x*x for x in range(4)}

# 合并（3.9+）
merged = {"a": 1} | {"b": 2}      # 新字典
d |= {"c": 3}                      # 原地合并
```

### 四、集合 set 与 frozenset

无序、不重复、可变。适合去重与集合运算。

```python
s = {1, 2, 3}
s.add(4)
s.discard(10)          # 不存在不报错
s.remove(1)            # 不存在会 KeyError

a, b = {1, 2, 3, 4}, {3, 4, 5, 6}
a & b                  # 交集 {3, 4}
a | b                  # 并集 {1, 2, 3, 4, 5, 6}
a - b                  # 差集 {1, 2}
a ^ b                  # 对称差 {1, 2, 5, 6}

# frozenset：不可变集合，可哈希，能做 dict key
fs = frozenset([1, 2, 3])
```

### 五、嵌套数据结构

列表套字典是 JSON / 数据库结果最常见的形态：

```python
students = [
    {"name": "Alice", "score": 90},
    {"name": "Bob", "score": 85},
]
# 按分数降序
sorted(students, key=lambda s: s["score"], reverse=True)
# 提取字段
[s["name"] for s in students]
```

### 六、collections 模块

```python
from collections import Counter, defaultdict, deque, OrderedDict, namedtuple, ChainMap

# Counter：计数器
Counter("a b a c".split()).most_common(2)   # [('a', 2), ('b', 1)]

# defaultdict：带默认值的字典
grouped = defaultdict(list)
grouped["fruit"].append("apple")   # 不需预先初始化

# deque：双端队列，左右两端 O(1) 增删
q = deque([1, 2, 3])
q.appendleft(0); q.append(4)
q.popleft()                         # 当队列用：FIFO

# OrderedDict：move_to_end / popitem(last=False)
od = OrderedDict([("a", 1), ("b", 2)])
od.move_to_end("a")

# namedtuple：见上文
# ChainMap：串联多个字典，按顺序查找
config = ChainMap({"lang": "zh"}, {"theme": "light", "lang": "en"})
config["lang"]   # "zh"（前面的优先）
```

### 七、浅拷贝 vs 深拷贝

```python
import copy
original = [[1, 2], [3, 4]]

shallow = copy.copy(original)      # 只复制外层，内层共享
deep = copy.deepcopy(original)     # 递归复制所有层
```

### 八、可变 vs 不可变作 dict key

只有**可哈希**（不可变）类型能作 dict 的 key：`int / str / tuple / frozenset` 可以，
`list / set / dict` 不行。需要“按集合分组”时，用 `frozenset` 当 key。

```python
{(1, 2): "tuple ok"}               # ✅
{frozenset({1, 2}): "set ok"}      # ✅
{[1, 2]: "list key"}               # ❌ TypeError: unhashable type
```

## 运行方式

```powershell
cd d:\python-learning\04-data-structures
uv run demo.py          # 运行示例
uv run exercises.py     # 运行练习（先填 TODO）
```

## 练习

见 [exercises.py](exercises.py)，包含 6 个练习：
1. 学生成绩单管理（list + dict 嵌套）
2. 词频统计（Counter）
3. 购物车（defaultdict）
4. 实现栈和队列（list + deque）
5. 去重并保持顺序（set 辅助）
6. 字典合并（推导式 + set 运算）

每个练习都有 `assert` 自动校验，未完成时给出友好提示。
