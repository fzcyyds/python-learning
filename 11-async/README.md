# 课程 11 · 异步编程：asyncio 实战

现代应用大量时间花在"等"上——等网络、等磁盘、等数据库。**异步编程**让一个线程在等待某个 I/O 时，先去做别的事，从而用单线程撑起高并发。Python 的异步核心是标准库 **`asyncio`**。

本课程只用标准库，无需任何第三方依赖。

## 学习目标

- 理解同步 vs 异步、I/O 密集型场景的本质
- 用 `async def` 定义协程、`await` 等待
- 用 `asyncio.run()` 运行顶层协程
- 用 `asyncio.create_task()` 并发调度
- 用 `asyncio.gather()` 并发执行多个协程
- 用 `asyncio.sleep()` 模拟 I/O
- 用 `asyncio.wait_for()` 做超时控制
- 用 `asyncio.Queue` 实现协程间通信
- 用 `asyncio.as_completed()` 按完成顺序取结果
- 处理协程异常
- 理解事件循环（event loop）基础概念
- 用 `concurrent.futures` 把同步阻塞 I/O 桥接进异步世界

## 一、同步 vs 异步：到底在等什么

**同步**：代码一行行执行，遇到 I/O 就**阻塞**，干等返回。
**异步**：遇到 I/O 不阻塞，先**挂起**当前任务，事件循环去调度别的任务，I/O 好了再回来继续。

```python
# 同步：3 个任务各 1 秒，串行总共 3 秒
def task_sync(i):
    time.sleep(1)
    return i
# 串行执行: t1 -> t2 -> t3  共 3 秒

# 异步：3 个任务各 1 秒，并发总共约 1 秒
async def task_async(i):
    await asyncio.sleep(1)
    return i
# gather 并发: t1 t2 t3 同时"睡"  共约 1 秒
```

> 关键：`asyncio.sleep(1)` 不是"真的睡 1 秒什么都不做"，而是"告诉事件循环：1 秒后再叫我"。期间循环可以去跑别的协程。`time.sleep(1)` 则是真的把线程卡死 1 秒。

**适合异步**：I/O 密集型——网络请求、数据库、文件读写。
**不适合异步**：CPU 密集型——大量计算（应用多进程 `concurrent.futures.ProcessPoolExecutor`）。

## 二、协程基础：async def / await

```python
import asyncio

async def hello():          # async def 定义的是"协程函数"
    print("hello start")
    await asyncio.sleep(1)   # await 把控制权交还事件循环
    print("hello end")
    return 42

# 调用 hello() 不会执行，只返回一个"协程对象"
coro = hello()
# 必须用事件循环跑它
asyncio.run(hello())
```

- `async def` 定义的函数叫**协程函数**，调用它返回**协程对象**（coroutine），不会立即执行。
- `await` 只能在 `async def` 里用，它暂停当前协程，等待一个 awaitable（协程/Task/Future）完成。
- 直接 `hello()` 不跑——必须交给事件循环。

## 三、运行顶层协程：asyncio.run()

```python
async def main():
    await hello()

asyncio.run(main())   # 创建事件循环、运行 main、关闭循环
```

`asyncio.run()` 是 Python 3.7+ 推荐的入口，自动管理事件循环的生命周期。一个程序通常只调用一次。

## 四、事件循环（Event Loop）概念

事件循环是异步的"调度中心"：

1. 维护一个待运行协程的队列
2. 不断取出协程执行，遇到 `await` 就挂起、注册回调
3. I/O 就绪或定时器到点，把对应协程重新放回队列
4. 循环往复，直到所有协程完成

```python
# 低层 API（通常不需要直接用）
loop = asyncio.new_event_loop()
loop.run_until_complete(main())
loop.close()
# 99% 场景用 asyncio.run() 就够了
```

## 五、并发调度：create_task / gather

### 5.1 create_task：把协程包装成 Task 立即调度

```python
async def main():
    t = asyncio.create_task(work("A", 1))   # 立即开始调度
    # ... 这里可以做别的事，t 在后台跑
    result = await t                          # 等它完成取结果
```

`create_task(coro)` 把协程包装成 `Task`，**立即**提交给事件循环调度（不像 `await coro` 要等到那行才跑）。

### 5.2 gather：并发跑多个协程，按输入顺序收集结果

```python
async def main():
    results = await asyncio.gather(
        work("A", 2),
        work("B", 1),
        work("C", 3),
    )
    print(results)   # ['A done', 'B done', 'C done']  顺序与输入一致
```

3 个任务并发，总耗时 ≈ max(2, 1, 3) = 3 秒，而不是 2+1+3=6 秒。

## 六、模拟 I/O：asyncio.sleep

```python
await asyncio.sleep(0.5)   # 非阻塞"睡"，把控制权让给事件循环
```

教学中用它模拟网络/磁盘耗时，**不要**在异步代码里用 `time.sleep()`（会卡死整个事件循环）。

## 七、超时控制：wait_for

```python
try:
    result = await asyncio.wait_for(slow_task(), timeout=2.0)
except asyncio.TimeoutError:
    print("超时了")
```

`wait_for(aw, timeout)` 在 `timeout` 秒内未完成就抛 `asyncio.TimeoutError`，并取消被等待的协程。

## 八、协程间通信：asyncio.Queue

```python
async def producer(q):
    for i in range(3):
        await asyncio.sleep(0.1)
        await q.put(i)

async def consumer(q):
    while True:
        item = await q.get()
        if item is None:   # 哨兵
            break
        print(f"消费 {item}")
        q.task_done()

async def main():
    q = asyncio.Queue()
    await asyncio.gather(producer(q), consumer(q))
```

`asyncio.Queue` 的 `put/get` 都是协程，队列满/空时会**协作式等待**，不会阻塞事件循环。

## 九、按完成顺序取结果：as_completed

```python
async def main():
    tasks = [asyncio.create_task(work(i, 3 - i)) for i in range(3)]
    for coro in asyncio.as_completed(tasks):
        result = await coro        # 谁先完成谁先返回
        print(result)
```

`gather` 按**输入顺序**返回结果；`as_completed` 按**完成顺序**逐个 yield，适合"谁好就先处理谁"的场景。

## 十、协程异常处理

```python
async def boom():
    raise ValueError("炸了")

async def main():
    # 方式1：gather 默认遇到异常整个 gather 抛出
    try:
        await asyncio.gather(boom(), work("A", 1))
    except ValueError as e:
        print(e)

    # 方式2：return_exceptions=True，异常作为结果返回
    results = await asyncio.gather(boom(), work("A", 1), return_exceptions=True)
    print(results)   # [ValueError('炸了'), 'A done']

    # 方式3：await Task 时 try/except
    t = asyncio.create_task(boom())
    try:
        await t
    except ValueError as e:
        print(f"任务异常: {e}")
```

## 十一、桥接同步阻塞 I/O：run_in_executor + concurrent.futures

现实中有些库是同步阻塞的（如 `requests`、`time.sleep`），直接在协程里调用会卡死事件循环。用执行器把它们丢到线程池/进程池：

```python
import asyncio
import time
from concurrent.futures import ThreadPoolExecutor

def blocking_download(url):   # 同步阻塞函数
    time.sleep(1)              # 模拟网络下载
    return f"{url} 的内容"

async def main():
    loop = asyncio.get_running_loop()
    # 把同步函数丢到线程池跑，返回一个可 await 的 future
    result = await loop.run_in_executor(
        None,   # 默认 ThreadPoolExecutor
        blocking_download,
        "https://example.com",
    )
    print(result)
```

> 这就是"用 asyncio + 标准库桥接同步 I/O"做并发下载的套路：主流程异步，阻塞调用扔线程池。

## 运行方式

```powershell
cd d:\python-learning\11-async
uv run demo.py
```

> 本课程**只依赖标准库 asyncio**，无需 `uv init` / `uv add`，`uv run` 会用 uv 托管的 Python 直接运行。

预期输出：顺序 vs 并发耗时对比、create_task 调度、wait_for 超时、生产者-消费者 Queue、as_completed 按序返回、执行器桥接下载模拟。

## 练习

见 [exercises.py](exercises.py)，按提示完成 4 个 TODO：
1. 实现并发计数器（多个协程并发自增，保证最终正确）
2. 用 gather 并发"下载"多个 URL（用 sleep 模拟，返回耗时对比）
3. 实现带超时的协程（超时返回默认值）
4. 实现生产者-消费者模型（Queue + 多消费者）
