"""课程 05 · 函数与模块 示例代码

运行方式（确保在 05-functions-modules 目录下）：
    uv run demo.py

本脚本系统演示 Python 函数定义、参数形式、lambda、高阶函数、
闭包、作用域、装饰器基础，以及模块导入与类型注解。
"""
from __future__ import annotations

import math
import random
import statistics
import sys
from functools import reduce

# Windows 控制台默认 GBK，遇到中文/emoji 会 UnicodeEncodeError
# 强制 stdout/stderr 用 UTF-8，是跨平台脚本的标准做法
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# ============================================================
# 一、函数定义 def / return / 多返回值
# ============================================================
def demo_def_return() -> None:
    print("== 一、函数定义 def / return / 多返回值 ==")

    def add(a: int, b: int) -> int:
        """两数相加（带类型注解与文档字符串）。"""
        return a + b

    def min_max(nums: list[int]) -> tuple[int, int]:
        """多返回值：本质是返回一个 tuple，可省略括号。"""
        return min(nums), max(nums)

    print(f"  add(2, 3) = {add(2, 3)}")
    lo, hi = min_max([3, 1, 4, 1, 5])
    print(f"  min_max 多返回值: lo={lo}, hi={hi}")
    # 没有返回值的函数默认返回 None
    def greet(name: str) -> None:
        print(f"  hi, {name}")
    print(f"  greet 返回值: {greet('Python')!r}")
    print()


# ============================================================
# 二、参数形式（位置 / 关键字 / 默认 / *args / **kwargs / 仅关键字 / 仅位置）
# ============================================================
def demo_parameters() -> None:
    print("== 二、参数形式 ==")

    # 1. 位置参数 + 关键字参数 + 默认参数
    def greet(name: str, greeting: str = "Hello") -> str:
        return f"{greeting}, {name}!"

    print(f"  位置参数: {greet('Alice')}")
    print(f"  关键字参数: {greet(name='Bob', greeting='Hi')}")

    # 2. 可变位置参数 *args：收集成 tuple
    def sum_all(*args: int) -> int:
        return sum(args)
    print(f"  *args 求和: sum_all(1, 2, 3, 4) = {sum_all(1, 2, 3, 4)}")

    # 3. 可变关键字参数 **kwargs：收集成 dict
    def show_info(**kwargs: object) -> None:
        for k, v in kwargs.items():
            print(f"    {k} = {v}")

    print("  **kwargs 收集:")
    show_info(name="Carol", age=20, city="Beijing")

    # 4. 仅关键字参数：* 之后的参数必须用关键字传递
    def create_user(name: str, *, age: int, active: bool = True) -> dict:
        return {"name": name, "age": age, "active": active}
    print(f"  仅关键字参数: {create_user('Dave', age=30)}")
    # create_user('Dave', 30)  # ❌ TypeError: age 是仅关键字参数

    # 5. 仅位置参数：/ 之前的参数必须用位置传递（3.8+）
    def power(base: float, exp: float, /) -> float:
        return base ** exp
    print(f"  仅位置参数: power(2, 10) = {power(2, 10)}")
    # power(base=2, exp=10)  # ❌ TypeError: 仅位置参数不能用关键字

    # 6. 组合：仅位置 / 普通 / 仅关键字
    def f(a: int, /, b: int, *, c: int) -> str:
        return f"a={a}, b={b}, c={c}"
    print(f"  组合形式: f(1, 2, c=3) = {f(1, 2, c=3)}")
    print()


# ============================================================
# 三、lambda 表达式
# ============================================================
def demo_lambda() -> None:
    print("== 三、lambda 表达式 ==")
    # lambda 参数: 表达式 —— 匿名函数，适合简单一次性场景
    square = lambda x: x * x
    print(f"  lambda 平方: square(5) = {square(5)}")

    # 常作为 key 函数
    points = [(1, 2), (3, 1), (0, 5)]
    print(f"  按第二个元素排序: {sorted(points, key=lambda p: p[1])}")
    print()


# ============================================================
# 四、高阶函数：map / filter / reduce / sorted(key=) / any / all
# ============================================================
def demo_higher_order() -> None:
    print("== 四、高阶函数 ==")
    nums = [1, 2, 3, 4, 5]

    # 1. map：对每个元素应用函数
    squared = list(map(lambda x: x * x, nums))
    print(f"  map 平方: {squared}")

    # 2. filter：过滤满足条件的元素
    evens = list(filter(lambda x: x % 2 == 0, nums))
    print(f"  filter 偶数: {evens}")

    # 3. reduce：累积归约（需从 functools 导入）
    product = reduce(lambda a, b: a * b, nums)   # 1*2*3*4*5
    print(f"  reduce 累乘: {product}")

    # 4. sorted(key=)：自定义排序
    words = ["banana", "apple", "cherry"]
    print(f"  sorted by length: {sorted(words, key=len)}")

    # 5. any / all：是否存在任一满足 / 是否全部满足
    print(f"  any > 4: {any(x > 4 for x in nums)}")
    print(f"  all > 0: {all(x > 0 for x in nums)}")
    print()


# ============================================================
# 五、闭包与函数作为返回值
# ============================================================
def demo_closure() -> None:
    print("== 五、闭包与函数作为返回值 ==")

    def make_counter(start: int = 0):
        """返回一个计数器闭包，内部状态 count 被封闭。"""
        count = start

        def counter() -> int:
            nonlocal count      # 引用外层变量并修改
            count += 1
            return count

        return counter          # 把函数作为返回值

    c1 = make_counter()
    print(f"  闭包计数器: {c1()}, {c1()}, {c1()}")
    c2 = make_counter(100)      # 独立的闭包实例
    print(f"  独立计数器: {c2()}, {c2()}")
    print()


# ============================================================
# 六、作用域 LEGB 规则、global、nonlocal
# ============================================================
DEMO_GLOBAL = "我是模块全局变量"


def demo_scope() -> None:
    print("== 六、作用域 LEGB 规则 ==")
    # LEGB 查找顺序：Local -> Enclosing -> Global -> Built-in
    enclosing = "外层函数变量"

    def inner() -> None:
        local = "局部变量"
        print(f"    L: {local}")
        print(f"    E: {enclosing}")
        print(f"    G: {DEMO_GLOBAL}")
        print(f"    B: {len([1, 2, 3])} (len 是内置函数)")

    inner()

    # global：在函数内修改全局变量
    counter = {"n": 0}  # 用 dict 演示，避免与 global 混淆

    def incr_global() -> None:
        global DEMO_GLOBAL
        DEMO_GLOBAL = "被函数修改后的全局变量"
        counter["n"] += 1

    incr_global()
    print(f"  global 修改后: {DEMO_GLOBAL}")
    print()


# ============================================================
# 七、装饰器基础
# ============================================================
def demo_decorator() -> None:
    print("== 七、装饰器基础 ==")

    # 装饰器：接收函数、返回新函数的函数，用 @语法 应用
    def log_call(func):
        def wrapper(*args, **kwargs):
            print(f"    [log] 调用 {func.__name__}({args}, {kwargs})")
            result = func(*args, **kwargs)
            print(f"    [log] {func.__name__} 返回 {result}")
            return result
        return wrapper

    @log_call
    def multiply(a: int, b: int) -> int:
        return a * b

    print(f"  @log_call 装饰 multiply:")
    print(f"  结果 = {multiply(3, 4)}")

    # @staticmethod / @classmethod 简介（深入在课程 08 / 06）
    class MathUtil:
        @staticmethod
        def add(a: int, b: int) -> int:
            return a + b

        @classmethod
        def pi(cls) -> float:
            return math.pi

    print(f"  @staticmethod: MathUtil.add(2, 3) = {MathUtil.add(2, 3)}")
    print(f"  @classmethod:  MathUtil.pi() = {MathUtil.pi():.4f}")
    print()


# ============================================================
# 八、模块导入：import / from...import / as / __name__
# ============================================================
def demo_import() -> None:
    print("== 八、模块导入 ==")
    # import 模块名
    print(f"  import math: math.pi = {math.pi:.5f}")
    # from 模块 import 名称
    from math import sqrt, ceil
    print(f"  from math import sqrt: sqrt(2) = {sqrt(2):.4f}")
    print(f"  from math import ceil: ceil(2.3) = {ceil(2.3)}")
    # as 起别名
    import statistics as st
    data = [1, 2, 3, 4, 5]
    print(f"  import statistics as st: mean = {st.mean(data)}, stdev = {st.pstdev(data):.4f}")
    # random 模块
    import random as rnd
    rnd.seed(42)            # 固定随机种子便于复现
    print(f"  random.seed(42) 后 randint(1,100) = {rnd.randint(1, 100)}")

    # __name__ == '__main__'：仅当直接运行时为 True，被导入时为模块名
    print(f"  __name__ == '__main__'? {__name__ == '__main__'} (直接运行本文件才为 True)")
    print()


# ============================================================
# 九、包（package）与 __init__.py
# ============================================================
def demo_package() -> None:
    print("== 九、包（package）与 __init__.py ==")
    # 包就是“包含 __init__.py 的目录”，用于组织多模块
    # 目录结构示例（仅讲解，不在本课程实际创建）：
    #
    #   mypkg/
    #   ├── __init__.py        # 标记该目录是包；可为空，也可做包级初始化
    #   ├── math_tools.py      # 子模块
    #   └── io_tools/
    #       └── __init__.py
    #
    # 导入方式：
    #   import mypkg                    # 导入包
    #   from mypkg import math_tools    # 导入子模块
    #   from mypkg.math_tools import add  # 导入子模块内的函数
    #
    # Python 3.3+ 支持“命名空间包”（无 __init__.py 也能导入），
    # 但传统包仍建议保留 __init__.py 以明确边界。
    print("  （包结构以注释形式展示，详见 README）")
    print()


# ============================================================
# 十、类型注解与文档字符串
# ============================================================
def demo_type_hints() -> None:
    print("== 十、类型注解与文档字符串 ==")
    from typing import Optional, Union

    def find_first(nums: list[int], target: int) -> Optional[int]:
        """返回 target 在 nums 中首次出现的索引，找不到返回 None。

        Args:
            nums: 整数列表。
            target: 要查找的目标值。

        Returns:
            索引或 None。
        """
        for i, n in enumerate(nums):
            if n == target:
                return i
        return None

    print(f"  Optional 返回: find_first([1,2,3], 2) = {find_first([1, 2, 3], 2)}")
    print(f"  Optional 返回: find_first([1,2,3], 9) = {find_first([1, 2, 3], 9)!r}")

    # Union：多种类型之一（Python 3.10+ 也可写 int | str）
    def to_str(x: Union[int, str]) -> str:
        return str(x)
    print(f"  Union 参数: to_str(123) = {to_str(123)!r}, to_str('abc') = {to_str('abc')!r}")

    # 文档字符串通过 __doc__ 访问
    print(f"  __doc__ 首行: {find_first.__doc__.splitlines()[0] if find_first.__doc__ else ''}")
    print()


# ============================================================
# 十一、综合演示：闭包计数器 + map/filter/reduce
# ============================================================
def demo_combined() -> None:
    print("== 十一、综合：闭包计数器 + 高阶函数 ==")

    # 用闭包做一个“带阈值的过滤器工厂”
    def make_threshold_filter(threshold: float):
        def keep(x: float) -> bool:
            return x > threshold
        return keep

    data = [1, 5, 2, 8, 3, 9, 4]
    keep_big = make_threshold_filter(4)
    filtered = list(filter(keep_big, data))
    print(f"  原数据: {data}")
    print(f"  过滤 > 4: {filtered}")
    # 用 reduce 求过滤后乘积
    product = reduce(lambda a, b: a * b, filtered, 1)
    print(f"  reduce 求乘积: {product}")
    print()


def main() -> None:
    demo_def_return()
    demo_parameters()
    demo_lambda()
    demo_higher_order()
    demo_closure()
    demo_scope()
    demo_decorator()
    demo_import()
    demo_package()
    demo_type_hints()
    demo_combined()
    print("✅ demo 运行完成。接下来请打开 exercises.py 完成练习。")


# __name__ == '__main__' 的典型用法：直接运行才执行 main，被导入时不执行
if __name__ == "__main__":
    main()
