"""课程 08 · 迭代器、生成器与装饰器 示例代码

运行方式（确保在 08-iterators-generators-decorators 目录下）：
    uv run demo.py

本脚本演示 Python 高级特性：迭代器协议、生成器、装饰器、functools、itertools。
所有代码仅用标准库，可直接 uv run。
"""
from __future__ import annotations

import sys
import time
import functools
import itertools

# Windows 控制台默认 GBK，强制 UTF-8 避免中文/emoji 报错
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# ============================================================
# 一、迭代器协议：自定义可迭代 Range 类
# ============================================================
class Range:
    """自定义可迭代对象，模拟 range(start, stop, step)。

    同时实现 __iter__ 和 __next__，本身既是可迭代对象也是迭代器。
    - __iter__ 返回一个迭代器（这里返回 self）
    - __next__ 返回下一个值，没有更多时抛 StopIteration
    """

    def __init__(self, start: int, stop: int, step: int = 1) -> None:
        self.current = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        # 返回自身作为迭代器（迭代器协议要求 __iter__ 返回一个迭代器）
        return self

    def __next__(self) -> int:
        if self.current >= self.stop:
            # 没有更多元素时必须抛出 StopIteration，for 循环会自动捕获
            raise StopIteration
        value = self.current
        self.current += self.step
        return value


def demo_iterator_protocol() -> None:
    print("== 一、迭代器协议 ==")
    r = Range(1, 6)
    print("Range(1, 6) 用 for 遍历:", list(r))

    # 用 iter() 和 next() 手动驱动迭代器
    r2 = Range(10, 50, 10)
    it = iter(r2)  # 等价于 r2.__iter__()
    print("手动 next():", next(it), next(it), next(it))
    # 再 next 会抛 StopIteration，for 循环会自动吞掉这个异常
    print()


# ============================================================
# 二、生成器函数 yield（含 yield from）
# ============================================================
def fibonacci(n: int):
    """用 yield 生成前 n 个斐波那契数。

    每次遇到 yield 就暂停并返回一个值；下次 next() 时从暂停处继续。
    """
    a, b = 0, 1
    count = 0
    while count < n:
        yield a
        a, b = b, a + b
        count += 1


def flatten(nested):
    """用 yield from 展平任意层嵌套序列。

    yield from 会把子生成器的所有值"原样"转发出来，避免再写一层 for。
    """
    for item in nested:
        if isinstance(item, (list, tuple)):
            yield from flatten(item)  # 委托给子生成器
        else:
            yield item


def demo_generator() -> None:
    print("== 二、生成器函数 yield ==")
    print("斐波那契前 10 项:", list(fibonacci(10)))
    print("展平嵌套序列:", list(flatten([1, [2, 3], [4, [5, 6]]])))
    # 生成器是"一次性"的：遍历完就空了
    g = fibonacci(5)
    print("第一次遍历:", list(g), "| 第二次遍历:", list(g), "（已空）")
    print()


# ============================================================
# 三、生成器表达式 vs 列表推导式（内存对比）
# ============================================================
def demo_genexpr_vs_listcomp() -> None:
    print("== 三、生成器表达式 vs 列表推导式 ==")
    # 列表推导式：一次性把所有结果放进内存
    squares_list = [x * x for x in range(10)]
    # 生成器表达式：惰性求值，逐个产出，几乎不占内存
    squares_gen = (x * x for x in range(10))

    print("列表推导式:", squares_list, "| 类型:", type(squares_list).__name__)
    print("生成器表达式:", list(squares_gen), "| 类型:", type(squares_gen).__name__)

    # 用 sys.getsizeof 对比内存占用
    big_list = [x for x in range(100000)]
    big_gen = (x for x in range(100000))
    print(f"10w 元素列表占内存: {sys.getsizeof(big_list)} 字节")
    print(f"10w 元素生成器占内存: {sys.getsizeof(big_gen)} 字节（固定大小，与元素数无关）")
    print()


# ============================================================
# 四、无限生成器 + 管道式组合
# ============================================================
def natural_numbers(start: int = 1):
    """无限生成器：从 start 开始的自然数，永不停止。"""
    n = start
    while True:
        yield n
        n += 1


def demo_pipeline() -> None:
    print("== 四、无限生成器 + 管道式组合 ==")
    # 管道：自然数 -> 过滤偶数 -> 平方 -> 只取前 5 个
    nums = natural_numbers(1)                # 1, 2, 3, ...
    evens = (n for n in nums if n % 2 == 0)  # 过滤偶数
    squares = (n * n for n in evens)         # 平方
    first5 = itertools.islice(squares, 5)    # 只取前 5 个
    print("前 5 个偶数的平方:", list(first5))
    print()


# ============================================================
# 五、装饰器原理：函数是一等公民 + 闭包
# ============================================================
def demo_closure() -> None:
    print("== 五、闭包基础 ==")
    # 函数是一等公民：可以作为参数、返回值，也可以被赋值给变量
    def make_multiplier(factor: int):
        def multiply(x: int) -> int:
            return x * factor  # 捕获外部变量 factor，形成闭包
        return multiply

    double = make_multiplier(2)
    triple = make_multiplier(3)
    print(f"double(5) = {double(5)}, triple(5) = {triple(5)}")
    # 查看闭包捕获的变量
    print("double 闭包捕获的变量:", double.__closure__[0].cell_contents)
    print()


# ============================================================
# 六、实用装饰器：@timer 计时
# ============================================================
def timer(func):
    """装饰器：测量函数执行时间。"""
    @functools.wraps(func)  # 保留原函数的 __name__、__doc__ 等元信息
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"  ⏱ {func.__name__} 耗时 {elapsed:.6f}s")
        return result
    return wrapper


# ============================================================
# 七、实用装饰器：@retry 重试（带参数装饰器）
# ============================================================
def retry(times: int = 3, delay: float = 0.0):
    """带参数的装饰器工厂：失败自动重试。

    注意"三层嵌套"结构：工厂 -> decorator -> wrapper。
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exc: Exception | None = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exc = e
                    print(f"  ⚠ 第 {attempt}/{times} 次失败: {e}")
                    if delay:
                        time.sleep(delay)
            assert last_exc is not None
            raise last_exc
        return wrapper
    return decorator


@timer
@retry(times=3)
def flaky_task() -> str:
    """模拟一个不稳定的任务（前两次失败，第三次成功）。"""
    # 通过函数属性计数，演示装饰器叠加：retry 在内层，timer 在外层
    flaky_task.calls += 1
    if flaky_task.calls < 3:
        raise ValueError("网络抖动")
    return "OK"


def demo_decorators() -> None:
    print("== 六/七、实用装饰器：@timer + @retry ==")
    flaky_task.calls = 0
    result = flaky_task()
    print(f"  最终结果: {result}")
    # 验证 functools.wraps 保留了元信息
    print(f"  函数名仍是: {flaky_task.__name__}（被 wraps 保留）")
    print(f"  文档字符串: {flaky_task.__doc__}")
    print()


# ============================================================
# 八、类装饰器
# ============================================================
class CallCounter:
    """类装饰器：统计函数被调用次数。

    类装饰器利用 __call__ 让实例像函数一样可调用。
    """

    def __init__(self, func) -> None:
        self.func = func
        self.count = 0
        functools.update_wrapper(self, func)  # 等价于 @functools.wraps

    def __call__(self, *args, **kwargs):
        self.count += 1
        print(f"  📞 {self.func.__name__} 第 {self.count} 次被调用")
        return self.func(*args, **kwargs)


@CallCounter
def greet(name: str) -> str:
    return f"Hello, {name}!"


def demo_class_decorator() -> None:
    print("== 八、类装饰器 ==")
    print(greet("Alice"))
    print(greet("Bob"))
    print(f"  总调用次数: {greet.count}")
    print()


# ============================================================
# 九、functools.lru_cache 加速递归
# ============================================================
@functools.lru_cache(maxsize=128)
def fib(n: int) -> int:
    """带缓存的递归斐波那契，避免重复计算。"""
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


def demo_lru_cache() -> None:
    print("== 九、functools.lru_cache 加速递归 ==")
    # 不加缓存的递归 fib(40) 会非常慢，加了 lru_cache 瞬间完成
    print(f"fib(50) = {fib(50)}")
    info = fib.cache_info()
    print(f"  缓存信息: 命中 {info.hits}, 未命中 {info.misses}, 当前大小 {info.currsize}")
    print()


# ============================================================
# 十、functools：partial / reduce / singledispatch
# ============================================================
def demo_functools_more() -> None:
    print("== 十、functools: partial / reduce / singledispatch ==")
    # partial：固定部分参数，生成新函数
    def power(base: int, exp: int) -> int:
        return base ** exp

    square = functools.partial(power, exp=2)
    print(f"partial 固定 exp=2: square(5) = {square(5)}")

    # reduce：把二元函数累积应用到序列
    product = functools.reduce(lambda x, y: x * y, [1, 2, 3, 4, 5])
    print(f"reduce 求 5!: {product}")

    # singledispatch：根据第一个参数类型分派（面向对象的"重载"替代品）
    @functools.singledispatch
    def describe(obj) -> str:
        return f"未知类型: {obj!r}"

    @describe.register(int)
    def _(obj: int) -> str:
        return f"整数: {obj}"

    @describe.register(list)
    def _(obj: list) -> str:
        return f"列表(长度 {len(obj)})"

    print(f"singledispatch: {describe(42)} / {describe([1, 2, 3])} / {describe(3.14)}")
    print()


# ============================================================
# 十一、itertools 常用工具（含 groupby 分组）
# ============================================================
def demo_itertools() -> None:
    print("== 十一、itertools 常用工具 ==")
    # chain：把多个可迭代对象串联
    print(f"chain([1,2],[3,4],[5]): {list(itertools.chain([1, 2], [3, 4], [5]))}")

    # count / cycle：无限迭代器（用 islice 截取）
    print(f"count(10,2) 前 5 项: {list(itertools.islice(itertools.count(10, 2), 5))}")
    print(f"cycle('AB') 前 6 项: {list(itertools.islice(itertools.cycle('AB'), 6))}")

    # starmap：把每组多个参数解包传给函数
    print(f"starmap(pow, [(2,3),(3,2)]): {list(itertools.starmap(pow, [(2, 3), (3, 2)]))}")

    # product / combinations / permutations
    print(f"product('AB','12'): {list(itertools.product('AB', '12'))}")
    print(f"combinations('ABC',2): {list(itertools.combinations('ABC', 2))}")
    print(f"permutations('AB',2): {list(itertools.permutations('AB', 2))}")

    # groupby：按 key 分组（注意：只对"连续相同 key"分组，需先排序！）
    students = [
        ("一班", "张三"), ("一班", "李四"), ("二班", "王五"),
        ("二班", "赵六"), ("一班", "钱七"),
    ]
    students.sort(key=lambda x: x[0])  # 先按班级排序
    print("groupby 按班级分组:")
    for cls, members in itertools.groupby(students, key=lambda x: x[0]):
        names = [m[1] for m in members]
        print(f"  {cls}: {names}")
    print()


def main() -> None:
    demo_iterator_protocol()
    demo_generator()
    demo_genexpr_vs_listcomp()
    demo_pipeline()
    demo_closure()
    demo_decorators()
    demo_class_decorator()
    demo_lru_cache()
    demo_functools_more()
    demo_itertools()
    print("✅ demo 运行完成。接下来请打开 exercises.py 完成练习。")


if __name__ == "__main__":
    main()
