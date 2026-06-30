"""课程 11 · 异步编程 练习

完成下面的 4 个 TODO，然后用 uv run 验证：
    uv run exercises.py

只用标准库 asyncio，无需安装任何第三方包。

练习目标：
    1. 并发计数器（多个协程并发自增，保证最终正确）
    2. 用 gather 并发"下载"多个 URL（用 sleep 模拟，返回耗时对比）
    3. 带超时的协程（超时返回默认值，不抛异常）
    4. 生产者-消费者模型（Queue + 多消费者）
"""
from __future__ import annotations

import asyncio
import sys
import time

# Windows 控制台默认 GBK，强制 UTF-8 避免中文/emoji 报错
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# ============================================================
# 练习 1：并发计数器
# ============================================================
async def exercise_1_concurrent_counter() -> int:
    """TODO 1：实现并发安全的计数器。

    要求：
      - 用 asyncio.Lock 保护一个共享计数变量
      - 启动 5 个协程，每个对计数器自增 1000 次
      - 全部完成后返回最终值（应为 5000）
      - 用 asyncio.gather 并发执行所有自增协程
    提示：
      - async with lock: 才能保证自增操作原子
      - 不加锁会怎样？可以试一试（会小于 5000）
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return 0


# ============================================================
# 练习 2：用 gather 并发"下载"多个 URL
# ============================================================
async def exercise_2_concurrent_download() -> tuple[list[str], float]:
    """TODO 2：模拟并发下载多个 URL，返回结果列表与总耗时。

    要求：
      - 定义 async def fake_download(url: str, seconds: float) -> str
        内部 await asyncio.sleep(seconds)，返回 f"{url} downloaded"
      - 给定 urls（见下方）和对应耗时，用 asyncio.gather 并发下载
      - 测量并发总耗时（用 time.perf_counter）
      - 返回 (结果列表, 总耗时秒数)
    验证：并发耗时 ≈ max(seconds)，远小于 sum(seconds)。
    """
    urls = [
        ("https://a.com", 0.3),
        ("https://b.com", 0.5),
        ("https://c.com", 0.2),
        ("https://d.com", 0.4),
    ]

    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return ([], 0.0)


# ============================================================
# 练习 3：带超时的协程（超时返回默认值）
# ============================================================
async def exercise_3_timeout_with_default() -> str:
    """TODO 3：实现带超时的协程，超时不抛异常而返回默认值。

    要求：
      - 定义 async def fetch_with_default(coro, timeout, default)
        用 asyncio.wait_for 等待 coro；若 asyncio.TimeoutError 则返回 default
      - 测试：对一个 sleep(1.0) 的协程设 timeout=0.3，应返回默认值 "默认"
      - 再对一个 sleep(0.1) 的协程设 timeout=0.3，应返回正常结果 "正常"
      - 返回两次测试的结果拼接，例如 "默认 | 正常"
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return ""


# ============================================================
# 练习 4：生产者-消费者模型（Queue + 多消费者）
# ============================================================
async def exercise_4_producer_consumer() -> int:
    """TODO 4：实现生产者-消费者模型。

    要求：
      - 1 个生产者协程：往 asyncio.Queue 放 6 件商品（每件生产间隔 0.05s）
      - 2 个消费者协程：从队列取商品消费（每件消费间隔 0.1s），收到 None 哨兵停止
      - 生产者放完商品后，放 2 个 None（每个消费者各一个）
      - 用 asyncio.gather 并发跑生产者+2消费者
      - 返回所有消费者消费的总件数（应为 6）
    提示：消费者拿到 None 时把 None 重新 put 回队列，让另一个消费者也能收到。
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return 0


async def amain() -> None:
    print("== 练习 1：并发计数器 ==")
    n = await exercise_1_concurrent_counter()
    print(f"  最终计数: {n} (期望 5000)")
    if n == 5000:
        print("  ✅ 正确")
    else:
        print("  ⚠️ 未完成或结果不对（期望 5000）")

    print("\n== 练习 2：并发下载 ==")
    results, dt = await exercise_2_concurrent_download()
    print(f"  结果: {results}")
    print(f"  并发耗时: {dt:.2f}s (期望 ≈ 0.5s，远小于 1.4s)")
    if results and dt < 1.0:
        print("  ✅ 并发生效")
    else:
        print("  ⚠️ 未完成或未并发")

    print("\n== 练习 3：带超时的协程 ==")
    r = await exercise_3_timeout_with_default()
    print(f"  结果: {r} (期望 '默认 | 正常')")
    if "默认" in r and "正常" in r:
        print("  ✅ 正确")
    else:
        print("  ⚠️ 未完成")

    print("\n== 练习 4：生产者-消费者 ==")
    total = await exercise_4_producer_consumer()
    print(f"  总消费件数: {total} (期望 6)")
    if total == 6:
        print("  ✅ 正确")
    else:
        print("  ⚠️ 未完成或结果不对")

    print("\n🎉 全部练习执行完毕（检查上面的 ✅/⚠️ 标记）。")


def main() -> None:
    asyncio.run(amain())


if __name__ == "__main__":
    main()
