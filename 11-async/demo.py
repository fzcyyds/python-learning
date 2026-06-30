"""课程 11 · 异步编程 示例代码

运行方式（确保在 11-async 目录下）：
    uv run demo.py

本脚本只用标准库 asyncio + concurrent.futures，演示：
  1. 同步 vs 异步 耗时对比
  2. create_task 并发调度
  3. gather 并发收集结果
  4. wait_for 超时控制
  5. asyncio.Queue 生产者-消费者
  6. as_completed 按完成顺序取结果
  7. 协程异常处理
  8. run_in_executor 桥接同步阻塞 I/O 模拟并发下载
"""
from __future__ import annotations

import asyncio
import sys
import time
from concurrent.futures import ThreadPoolExecutor

# Windows 控制台默认 GBK，遇到 emoji/中文会 UnicodeEncodeError
# 强制 stdout/stderr 用 UTF-8，是跨平台脚本的标准做法
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# ============================================================
# 一、同步 vs 异步：耗时对比
# ============================================================
def sync_task(task_id: str, seconds: float) -> str:
    """同步任务：用 time.sleep 阻塞线程。"""
    time.sleep(seconds)
    return f"[同步]{task_id} 完成(耗时 {seconds}s)"


async def async_task(task_id: str, seconds: float) -> str:
    """异步任务：用 asyncio.sleep 让出控制权。"""
    await asyncio.sleep(seconds)
    return f"[异步]{task_id} 完成(耗时 {seconds}s)"


async def demo_sync_vs_async() -> None:
    print("=" * 60)
    print("一、同步 vs 异步：5 个任务各 1 秒")
    print("=" * 60)

    # --- 同步串行：5 个任务各 1 秒，总共约 5 秒 ---
    print("\n[1] 同步串行 (time.sleep 阻塞)")
    t0 = time.perf_counter()
    sync_results = []
    for i in range(5):
        sync_results.append(sync_task(f"T{i}", 1.0))
    t_sync = time.perf_counter() - t0
    for r in sync_results:
        print(f"  {r}")
    print(f"  >>> 同步总耗时: {t_sync:.2f}s")

    # --- 异步并发：5 个任务各 1 秒，总共约 1 秒 ---
    print("\n[2] 异步并发 (asyncio.gather)")
    t0 = time.perf_counter()
    async_results = await asyncio.gather(*(async_task(f"T{i}", 1.0) for i in range(5)))
    t_async = time.perf_counter() - t0
    for r in async_results:
        print(f"  {r}")
    print(f"  >>> 异步总耗时: {t_async:.2f}s")
    print(f"\n  小结：5 个 1 秒任务，同步≈{t_sync:.1f}s，异步≈{t_async:.1f}s，并发省时明显。")


# ============================================================
# 二、create_task：并发调度
# ============================================================
async def demo_create_task() -> None:
    print("\n" + "=" * 60)
    print("二、create_task：把协程立即调度起来")
    print("=" * 60)

    async def work(name: str, seconds: float) -> str:
        print(f"  [{name}] 开始工作，需要 {seconds}s")
        await asyncio.sleep(seconds)
        print(f"  [{name}] 完成")
        return f"{name}结果"

    # create_task 立即把协程提交调度，不等 await 就开始跑
    t1 = asyncio.create_task(work("A", 0.3))
    t2 = asyncio.create_task(work("B", 0.2))
    t3 = asyncio.create_task(work("C", 0.4))

    # 在任务后台跑的同时，主协程可以做别的事
    print("  主协程: 任务已提交，我先做点别的...")
    await asyncio.sleep(0.1)
    print("  主协程: 别的事做完了，现在来等结果")

    # 按需 await 各任务
    r1 = await t1
    r2 = await t2
    r3 = await t3
    print(f"  收集结果: {r1}, {r2}, {r3}")
    print("\n  小结：create_task 让协程'立即开始'，await 只是'等结果'，两者解耦。")


# ============================================================
# 三、wait_for：超时控制
# ============================================================
async def demo_wait_for() -> None:
    print("\n" + "=" * 60)
    print("三、wait_for：超时控制")
    print("=" * 60)

    async def slow_operation(seconds: float) -> str:
        await asyncio.sleep(seconds)
        return f"熬过了 {seconds}s"

    # --- 未超时 ---
    print("\n[1] 任务 0.3s，超时 1.0s —— 正常完成")
    try:
        r = await asyncio.wait_for(slow_operation(0.3), timeout=1.0)
        print(f"  结果: {r}")
    except asyncio.TimeoutError:
        print("  超时了")

    # --- 超时 ---
    print("\n[2] 任务 1.0s，超时 0.3s —— 触发超时")
    try:
        r = await asyncio.wait_for(slow_operation(1.0), timeout=0.3)
        print(f"  结果: {r}")
    except asyncio.TimeoutError:
        print("  捕获 asyncio.TimeoutError：任务被取消，未在 0.3s 内完成")
    print("\n  小结：wait_for 超时会自动取消被等待的协程，防止无限等待。")


# ============================================================
# 四、asyncio.Queue：生产者-消费者
# ============================================================
async def demo_queue() -> None:
    print("\n" + "=" * 60)
    print("四、asyncio.Queue：生产者-消费者")
    print("=" * 60)

    async def producer(q: asyncio.Queue, name: str, n: int) -> None:
        for i in range(n):
            item = f"{name}-item{i}"
            await asyncio.sleep(0.05)   # 模拟生产耗时
            await q.put(item)
            print(f"  [生产者{name}] 放入 {item}")
        # 生产结束放哨兵
        await q.put(None)

    async def consumer(q: asyncio.Queue, name: str) -> int:
        count = 0
        while True:
            item = await q.get()
            if item is None:
                # 把哨兵传给下一个消费者
                await q.put(None)
                break
            await asyncio.sleep(0.03)   # 模拟消费耗时
            count += 1
            print(f"  [消费者{name}] 取走 {item}")
            q.task_done()
        return count

    q: asyncio.Queue = asyncio.Queue()
    # 2 个生产者各放 3 件，2 个消费者消费；只放 1 个哨兵会被第一个看到的消费者转发
    # 为简化：每个生产者放自己的哨兵，消费者收到任意一个 None 就退出并转发
    t0 = time.perf_counter()
    results = await asyncio.gather(
        producer(q, "P1", 3),
        producer(q, "P2", 3),
        consumer(q, "C1"),
        consumer(q, "C2"),
    )
    dt = time.perf_counter() - t0
    # results: [None, None, C1消费数, C2消费数]
    print(f"  C1 消费 {results[2]} 件，C2 消费 {results[3]} 件，合计 {results[2]+results[3]}")
    print(f"  总耗时: {dt:.2f}s (并发生产消费)")
    print("\n  小结：asyncio.Queue 的 put/get 都是协程，队列满/空时协作式等待，不阻塞事件循环。")


# ============================================================
# 五、as_completed：按完成顺序取结果
# ============================================================
async def demo_as_completed() -> None:
    print("\n" + "=" * 60)
    print("五、as_completed：谁先完成谁先返回")
    print("=" * 60)

    async def fetch(url: str, seconds: float) -> str:
        await asyncio.sleep(seconds)
        return f"{url} ({seconds}s)"

    # 让每个任务耗时不同，看返回顺序
    tasks = [
        asyncio.create_task(fetch("url-0", 0.5)),
        asyncio.create_task(fetch("url-1", 0.2)),
        asyncio.create_task(fetch("url-2", 0.4)),
        asyncio.create_task(fetch("url-3", 0.1)),
    ]

    print("  提交顺序: url-0(0.5s) url-1(0.2s) url-2(0.4s) url-3(0.1s)")
    print("  完成顺序:")
    for coro in asyncio.as_completed(tasks):
        r = await coro
        print(f"    -> {r}")
    print("\n  小结：as_completed 按完成时间逐个返回，适合'谁好就先处理谁'的场景。")


# ============================================================
# 六、协程异常处理
# ============================================================
async def demo_exception() -> None:
    print("\n" + "=" * 60)
    print("六、协程异常处理")
    print("=" * 60)

    async def boom():
        await asyncio.sleep(0.1)
        raise ValueError("故意炸了")

    async def ok():
        await asyncio.sleep(0.1)
        return "正常完成"

    # 方式1：gather 默认遇异常整个 gather 抛出
    print("\n[1] gather 默认：一个炸全炸")
    try:
        await asyncio.gather(boom(), ok())
    except ValueError as e:
        print(f"  捕获: {e}")

    # 方式2：return_exceptions=True，异常作为结果返回
    print("\n[2] gather(return_exceptions=True)：异常作为结果")
    results = await asyncio.gather(boom(), ok(), return_exceptions=True)
    for i, r in enumerate(results):
        if isinstance(r, Exception):
            print(f"  任务{i}: 异常 {type(r).__name__}: {r}")
        else:
            print(f"  任务{i}: 正常 {r}")

    # 方式3：await Task 时 try/except
    print("\n[3] await Task + try/except")
    t = asyncio.create_task(boom())
    try:
        await t
    except ValueError as e:
        print(f"  捕获任务异常: {e}")
    print("\n  小结：return_exceptions=True 适合'尽力而为'批量执行，不因个别失败丢全部结果。")


# ============================================================
# 七、run_in_executor：桥接同步阻塞 I/O（并发下载模拟）
# ============================================================
async def demo_executor() -> None:
    print("\n" + "=" * 60)
    print("七、run_in_executor：桥接同步阻塞 I/O（并发下载模拟）")
    print("=" * 60)

    # 模拟一个同步阻塞的下载函数（现实里就是 requests.get）
    def sync_download(url: str) -> str:
        time.sleep(0.5)   # 阻塞 0.5s
        return f"{url} 的内容(2KB)"

    urls = [
        "https://site-a.com",
        "https://site-b.com",
        "https://site-c.com",
        "https://site-d.com",
    ]

    loop = asyncio.get_running_loop()

    # --- 串行下载（同步阻塞，逐个）---
    print("\n[1] 串行下载（同步阻塞）")
    t0 = time.perf_counter()
    serial = [sync_download(u) for u in urls]
    t_serial = time.perf_counter() - t0
    for r in serial:
        print(f"  {r}")
    print(f"  串行总耗时: {t_serial:.2f}s")

    # --- 并发下载：把同步函数丢线程池，主流程异步等待 ---
    print("\n[2] 并发下载（run_in_executor + ThreadPoolExecutor）")
    t0 = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = [loop.run_in_executor(pool, sync_download, u) for u in urls]
        concurrent = await asyncio.gather(*futures)
    t_concurrent = time.perf_counter() - t0
    for r in concurrent:
        print(f"  {r}")
    print(f"  并发总耗时: {t_concurrent:.2f}s")
    print(f"\n  小结：4 个 0.5s 的阻塞下载，串行≈{t_serial:.1f}s，线程池并发≈{t_concurrent:.1f}s。")
    print("  这就是把同步阻塞库塞进 asyncio 的标准套路：run_in_executor 扔回线程池。")


async def amain() -> None:
    await demo_sync_vs_async()
    await demo_create_task()
    await demo_wait_for()
    await demo_queue()
    await demo_as_completed()
    await demo_exception()
    await demo_executor()
    print("\n✅ demo 运行完成。打开 exercises.py 完成 4 个练习。")


def main() -> None:
    # asyncio.run 是顶层入口，自动创建/关闭事件循环
    asyncio.run(amain())


if __name__ == "__main__":
    main()
