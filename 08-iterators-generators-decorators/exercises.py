"""课程 08 · 迭代器、生成器与装饰器 练习

完成下面的 TODO，然后用 uv run 验证：
    uv run exercises.py

每个练习都用 assert 自动验证，未完成会给出友好提示。
"""
from __future__ import annotations

import sys
import time
import functools

# Windows 控制台默认 GBK，强制 UTF-8 避免中文/emoji 报错
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# ============================================================
# 练习 1：实现自定义迭代器
# ============================================================
class Countdown:
    """TODO 1：实现一个倒计时迭代器，从 n 倒数到 1（含 1）。

    要求同时实现 __iter__ 和 __next__，到 0 时抛 StopIteration。
    用法：list(Countdown(3)) == [3, 2, 1]
    """

    def __init__(self, n: int) -> None:
        self.n = n

    def __iter__(self):
        # TODO: 返回迭代器（通常返回 self）
        pass

    def __next__(self) -> int:
        # TODO: 返回当前值并递减，到 0 时抛 StopIteration
        pass


# ============================================================
# 练习 2：用生成器实现分块读取（模拟读取大文件）
# ============================================================
def chunked_reader(items, chunk_size: int):
    """TODO 2：用 yield 实现分块读取生成器。

    把 items 按 chunk_size 切片，每次 yield 一块（list）。
    例如 chunked_reader([1,2,3,4,5], 2) 依次产出 [1,2], [3,4], [5]。
    提示：这是处理大文件的常见模式，避免一次性把整文件读进内存。
    """
    # TODO: 在此写代码
    pass


# ============================================================
# 练习 3：写一个限流装饰器
# ============================================================
def rate_limit(calls_per_second: int = 2):
    """TODO 3：带参数的限流装饰器。

    被装饰的函数每秒最多调用 calls_per_second 次，
    超出频率时用 time.sleep 阻塞到下一个可调用时刻。
    提示：
      - 最小间隔 = 1.0 / calls_per_second
      - 用一个可变容器（如 list 或 dict）保存上一次调用时间，闭包才能修改它
    """

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # TODO: 实现限流逻辑（计算需要等待的秒数并 sleep）
            pass
        return wrapper
    return decorator


# ============================================================
# 练习 4：用 lru_cache 优化"爬虫模拟"
# ============================================================
@functools.lru_cache(maxsize=None)
def fetch(url: str) -> str:
    """TODO 4：模拟爬虫，对同一 URL 返回相同内容并命中缓存。

    要求：
      - 函数内部用 time.sleep(0.05) 模拟网络延迟
      - 返回 f"<html>{url}</html>"
      - 已用 @functools.lru_cache 装饰，第二次访问同一 url 应命中缓存（几乎不耗时）
    验证：用 fetch.cache_info() 可以看到 hits/misses。
    """
    # TODO: 在此写代码
    pass


def main() -> None:
    print("== 练习 1：自定义迭代器 Countdown ==")
    cd = Countdown(5)
    result = list(cd)
    print("list(Countdown(5)) =", result)
    assert result == [5, 4, 3, 2, 1], f"期望 [5,4,3,2,1]，得到 {result}"
    print("✓ 通过\n")

    print("== 练习 2：分块生成器 ==")
    chunks = list(chunked_reader([1, 2, 3, 4, 5, 6, 7], 3))
    print("chunks =", chunks)
    assert chunks == [[1, 2, 3], [4, 5, 6], [7]], f"得到 {chunks}"
    print("✓ 通过\n")

    print("== 练习 3：限流装饰器 ==")

    @rate_limit(calls_per_second=5)
    def ping() -> str:
        return "pong"

    start = time.perf_counter()
    for _ in range(5):
        ping()
    elapsed = time.perf_counter() - start
    print(f"5 次调用耗时 {elapsed:.3f}s（5 次/秒 ⇒ 至少约 0.8s）")
    assert elapsed >= 0.8, "限流器应让 5 次/秒的调用至少等待约 0.8 秒"
    print("✓ 通过\n")

    print("== 练习 4：lru_cache 缓存爬虫 ==")
    fetch.cache_clear()
    t1 = time.perf_counter()
    r1 = fetch("https://a.com")
    t1 = time.perf_counter() - t1
    t2 = time.perf_counter()
    r2 = fetch("https://a.com")
    t2 = time.perf_counter() - t2
    print(f"第一次: {r1} 耗时 {t1:.3f}s")
    print(f"第二次: {r2} 耗时 {t2:.3f}s（应明显更快）")
    assert r1 == r2 == "<html>https://a.com</html>", "返回值不正确"
    assert t2 < t1, "第二次应命中缓存，应更快"
    info = fetch.cache_info()
    print(f"缓存信息: {info}")
    assert info.hits >= 1, "应至少有 1 次缓存命中"
    print("✓ 通过\n")

    print("🎉 全部练习完成！")


if __name__ == "__main__":
    main()
