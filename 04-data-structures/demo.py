"""课程 04 · 数据结构 示例代码

运行方式（确保在 04-data-structures 目录下）：
    uv run demo.py

本脚本系统演示 Python 内置数据结构（list/tuple/dict/set）
以及 collections 模块的常用工具，并展示浅拷贝与深拷贝的区别。
"""
from __future__ import annotations

import sys
from collections import ChainMap, Counter, OrderedDict, defaultdict, deque, namedtuple

# Windows 控制台默认 GBK，遇到中文/emoji 会 UnicodeEncodeError
# 强制 stdout/stderr 用 UTF-8，是跨平台脚本的标准做法
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# ============================================================
# 一、列表 list
# ============================================================
def demo_list() -> None:
    print("== 一、列表 list ==")

    # 1. 创建
    nums = [1, 2, 3, 4, 5]
    empty: list[int] = []                # 空列表
    from_range = list(range(5))          # [0, 1, 2, 3, 4]
    print(f"  创建: nums={nums}, empty={empty}, from_range={from_range}")

    # 2. 索引（支持负索引）与切片 [start:stop:step]
    print(f"  索引: nums[0]={nums[0]}, nums[-1]={nums[-1]}")
    print(f"  切片: nums[1:3]={nums[1:3]}, nums[::-1]={nums[::-1]}")

    # 3. 增删改
    nums.append(6)              # 末尾追加
    nums.insert(0, 0)           # 指定位置插入
    nums.extend([7, 8])         # 批量追加
    print(f"  增: append/insert/extend 后 -> {nums}")
    nums.remove(8)              # 按值删除（首个匹配）
    popped = nums.pop()         # 弹出末尾
    nums[0] = 100               # 修改
    del nums[1]                 # 按索引删除
    print(f"  删/改: remove/pop/del 后 -> {nums}, popped={popped}")

    # 4. 排序：sort 原地、sorted 返回新列表、reverse 原地反转
    data = [3, 1, 4, 1, 5, 9, 2, 6]
    print(f"  sorted(data)={sorted(data)} (原列表不变 data={data})")
    data.sort()                 # 原地升序
    print(f"  data.sort() 后 -> {data}")
    data.sort(reverse=True)     # 原地降序
    print(f"  data.sort(reverse=True) 后 -> {data}")
    data.reverse()              # 原地反转
    print(f"  data.reverse() 后 -> {data}")
    # sorted + key：按绝对值排序
    print(f"  sorted by abs: {sorted([-3, 1, -4, 2], key=abs)}")

    # 5. 查找：index(值)、count(值)、in 判断
    print(f"  index(5)={data.index(5)}, count(1)={data.count(1)}, 9 in data -> {9 in data}")

    # 6. 复制：copy 是浅拷贝（等价于 list[:] 或 list.copy()）
    a = [[1, 2], [3, 4]]
    b = a.copy()                # 浅拷贝：外层新对象，内层仍共享
    b.append([5])
    b[0].append(99)             # 修改内层列表 -> a 也会受影响
    print(f"  浅拷贝: a={a}, b={b}  (注意 a[0] 也被改了)")

    # 7. 列表解析（推导式）
    squares = [x * x for x in range(5)]
    evens = [x for x in range(10) if x % 2 == 0]
    pairs = [(x, y) for x in range(2) for y in range(2)]
    print(f"  列表解析: squares={squares}, evens={evens}, pairs={pairs}")
    print()


# ============================================================
# 二、元组 tuple
# ============================================================
def demo_tuple() -> None:
    print("== 二、元组 tuple ==")

    # 1. 创建
    t = (1, 2, 3)
    single = (42,)              # 单元素元组必须带逗号
    no_paren = 1, 2, 3          # 括号可省略
    print(f"  创建: t={t}, single={single}, no_paren={no_paren}")

    # 2. 解包
    x, y, z = t
    a, *rest = (1, 2, 3, 4)     # 星号收集剩余
    print(f"  解包: x={x}, y={y}, z={z}; a={a}, rest={rest}")

    # 3. 不可变性
    print(f"  不可变: t[0]={t[0]} (但 t[0]=9 会抛 TypeError)")

    # 4. namedtuple：具名元组，像类一样可读
    Point = namedtuple("Point", ["x", "y"])
    p = Point(3, 4)
    print(f"  namedtuple: p={p}, p.x={p.x}, p.y={p.y}")
    print()


# ============================================================
# 三、字典 dict
# ============================================================
def demo_dict() -> None:
    print("== 三、字典 dict ==")

    # 1. 创建
    d = {"name": "Alice", "age": 18}
    d2 = dict(name="Bob", age=20)
    d3 = dict([("a", 1), ("b", 2)])  # 由序列构造
    print(f"  创建: d={d}, d2={d2}, d3={d3}")

    # 2. 访问 / get（不存在返回默认值，不报错）
    print(f"  访问: d['name']={d['name']}, d.get('age')={d.get('age')}, d.get('x', -1)={d.get('x', -1)}")

    # 3. 增删改
    d["city"] = "Beijing"       # 新增/修改
    d["age"] = 19               # 修改
    d.setdefault("score", 100)  # 键不存在才设置
    print(f"  增改后: {d}")
    del d["city"]               # 删除键
    d.pop("score")              # 弹出键
    print(f"  删除后: {d}")

    # 4. keys / values / items
    print(f"  keys={list(d.keys())}, values={list(d.values())}, items={list(d.items())}")

    # 5. update 合并
    d.update({"age": 21, "grade": "A"})
    print(f"  update 后: {d}")

    # 6. 字典推导式
    sq = {x: x * x for x in range(4)}
    print(f"  字典推导式: {sq}")

    # 7. 合并运算符 | （3.9+），| 原地合并用 |=
    merged = {"a": 1} | {"b": 2, "a": 99}
    print(f"  合并 |: {merged}")

    # 8. 3.7+ 字典保持插入顺序
    ordered = {"z": 1, "a": 2, "m": 3}
    print(f"  插入顺序保持: {list(ordered.keys())}")
    print()


# ============================================================
# 四、集合 set 与 frozenset
# ============================================================
def demo_set() -> None:
    print("== 四、集合 set 与 frozenset ==")

    # 1. 创建
    s = {1, 2, 3}
    s2 = set([3, 4, 5])         # 由可迭代对象构造
    print(f"  创建: s={s}, s2={s2}")

    # 2. 增删
    s.add(4)
    s.discard(10)               # 不存在不报错（remove 会报错）
    s.remove(1)
    print(f"  增删后: s={s}")

    # 3. 集合运算：& 交 | 并 - 差 ^ 对称差
    a = {1, 2, 3, 4}
    b = {3, 4, 5, 6}
    print(f"  a={a}, b={b}")
    print(f"  交集 &: {a & b}")
    print(f"  并集 |: {a | b}")
    print(f"  差集 -: {a - b}")
    print(f"  对称差 ^: {a ^ b}")

    # 4. 成员判断与去重
    print(f"  3 in a -> {3 in a}")
    print(f"  去重: {list({1, 1, 2, 2, 3, 3})}")

    # 5. frozenset：不可变集合，可作为 dict 的 key
    fs = frozenset([1, 2, 3])
    print(f"  frozenset: {fs}, 可哈希 -> {hash(fs) != 0}")
    print()


# ============================================================
# 五、嵌套数据结构
# ============================================================
def demo_nested() -> None:
    print("== 五、嵌套数据结构 ==")
    # 列表套字典：常见于 JSON / 数据库结果
    students = [
        {"name": "Alice", "score": 90},
        {"name": "Bob", "score": 85},
        {"name": "Carol", "score": 95},
    ]
    # 按分数降序
    ranked = sorted(students, key=lambda s: s["score"], reverse=True)
    print(f"  按分数降序: {ranked}")
    # 提取所有姓名
    names = [s["name"] for s in students]
    print(f"  所有姓名: {names}")
    print()


# ============================================================
# 六、collections 模块
# ============================================================
def demo_collections() -> None:
    print("== 六、collections 模块 ==")

    # 1. Counter：计数器，统计词频
    text = "the quick brown fox jumps over the lazy dog the fox"
    words = text.split()
    counter = Counter(words)
    print(f"  Counter 词频: {counter}")
    print(f"  出现最多的 2 个: {counter.most_common(2)}")

    # 2. defaultdict：带默认值的字典，常用于分组
    pairs = [("fruit", "apple"), ("fruit", "banana"), ("veg", "carrot")]
    grouped: dict[str, list[str]] = defaultdict(list)
    for category, item in pairs:
        grouped[category].append(item)
    print(f"  defaultdict 分组: {dict(grouped)}")

    # 3. deque：双端队列，左右两端 O(1) 增删
    q: deque[int] = deque([1, 2, 3])
    q.appendleft(0)
    q.append(4)
    print(f"  deque 队列: {list(q)}; popleft -> {q.popleft()}")
    # 当队列用：先进先出
    queue: deque[int] = deque()
    for i in range(3):
        queue.append(i)         # 入队
    first = queue.popleft()     # 出队（FIFO）
    print(f"  作为队列 FIFO: 出队={first}, 剩余={list(queue)}")

    # 4. OrderedDict：3.7+ 普通 dict 已有序，但 OrderedDict 仍提供 move_to_end 等
    od = OrderedDict([("a", 1), ("b", 2), ("c", 3)])
    od.move_to_end("a")
    print(f"  OrderedDict move_to_end('a'): {list(od.items())}")

    # 5. namedtuple（同上，此处再展示一次）
    Person = namedtuple("Person", "name age")
    p = Person("Dave", 30)
    print(f"  namedtuple: {p}, 字段 -> {p._fields}")

    # 6. ChainMap：把多个字典“串联”成一个视图，按顺序查找
    defaults = {"theme": "light", "lang": "en"}
    user = {"lang": "zh"}       # 用户配置覆盖默认
    config = ChainMap(user, defaults)
    print(f"  ChainMap: lang={config['lang']}, theme={config['theme']}")
    print()


# ============================================================
# 七、浅拷贝 vs 深拷贝
# ============================================================
def demo_copy() -> None:
    print("== 七、浅拷贝 vs 深拷贝 ==")
    import copy

    original = [[1, 2], [3, 4], {"k": "v"}]

    # 浅拷贝：只复制最外层，内层对象仍共享引用
    shallow = copy.copy(original)
    shallow[0].append(99)
    print(f"  浅拷贝改内层: original={original}")   # 原对象也被改

    # 重置后演示深拷贝
    original = [[1, 2], [3, 4], {"k": "v"}]
    deep = copy.deepcopy(original)              # 深拷贝：递归复制所有层
    deep[0].append(99)
    print(f"  深拷贝改内层: original={original}")   # 原对象不受影响
    print()


# ============================================================
# 八、可变 vs 不可变类型作为 dict key
# ============================================================
def demo_dict_key() -> None:
    print("== 八、可变 vs 不可变类型作为 dict key ==")
    # 不可变类型（int/str/tuple/frozenset）可哈希，能作 key
    ok = {(1, 2): "tuple ok", "name": "str ok", frozenset([1]): "frozenset ok"}
    print(f"  不可变作 key: {ok}")

    # 可变类型（list/set/dict）不可哈希，不能作 key
    try:
        bad = {[1, 2]: "list as key"}   # TypeError
    except TypeError as e:
        print(f"  list 作 key 抛异常: {e}")

    # 实用技巧：需要“按集合分组”时，用 frozenset 做 key
    seen: dict[frozenset, str] = {
        frozenset({1, 2, 3}): "第一组",
        frozenset({3, 2, 1}): "会被合并（集合相等）",
    }
    print(f"  用 frozenset 做 key 去重: {len(seen)} 组")
    print()


# ============================================================
# 九、综合演示：Counter 统计词频 + 字典排序
# ============================================================
def demo_word_freq() -> None:
    print("== 九、综合：词频统计 + 字典排序 ==")
    text = "python is great python is fun python is powerful"
    counter = Counter(text.split())
    # 按“频次降序、词升序”排序
    sorted_freq = dict(
        sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))
    )
    print(f"  词频统计: {dict(counter)}")
    print(f"  排序后  : {sorted_freq}")
    print()


def main() -> None:
    demo_list()
    demo_tuple()
    demo_dict()
    demo_set()
    demo_nested()
    demo_collections()
    demo_copy()
    demo_dict_key()
    demo_word_freq()
    print("✅ demo 运行完成。接下来请打开 exercises.py 完成练习。")


if __name__ == "__main__":
    main()
