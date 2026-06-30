# 课程 08 · 迭代器、生成器与装饰器 高级特性

Python 的"高级特性"往往用更少的代码表达更复杂的控制流。本课程串起三大主题：**迭代器协议**、**生成器**、**装饰器**，并补充 `functools` 与 `itertools` 两大工具库。

## 学习目标

- 理解可迭代对象（Iterable）与迭代器（Iterator）协议：`__iter__`、`__next__`、`StopIteration`
- 熟练使用 `iter()` / `next()`，能自定义迭代器
- 用 `yield` 和 `yield from` 写生成器，理解惰性求值
- 区分生成器表达式与列表推导式，掌握内存取舍
- 用无限生成器 + 管道组合处理数据流
- 理解装饰器原理：函数是一等公民、闭包、`@` 语法糖
- 用 `functools.wraps` 保留元信息，会写带参数装饰器和类装饰器
- 掌握 `functools`：`lru_cache`、`partial`、`reduce`、`singledispatch`
- 了解 `itertools`：`chain`、`count`、`cycle`、`islice`、`groupby`、`starmap`、`product`/`combinations`/`permutations`

## 一、迭代器协议

凡是能 `for` 遍历的对象都是**可迭代对象（Iterable）**，它实现 `__iter__()` 返回一个**迭代器（Iterator）**；迭代器实现 `__next__()` 返回下一个值，结束时抛 `StopIteration`。

```python
class Range:
    def __init__(self, start, stop, step=1):
        self.current, self.stop, self.step = start, stop, step
    def __iter__(self):      # 返回迭代器（这里返回自身）
        return self
    def __next__(self):      # 返回下一个值
        if self.current >= self.stop:
            raise StopIteration
        v = self.current
        self.current += self.step
        return v

list(Range(1, 5))            # [1, 2, 3, 4]

# 手动驱动
it = iter(Range(10, 30, 10)) # iter() 等价于 obj.__iter__()
next(it)                     # 10
next(it)                     # 20
```

> 一个对象如果同时实现 `__iter__` 和 `__next__`，就既是可迭代对象也是迭代器。

## 二、生成器函数 yield

含 `yield` 的函数叫**生成器函数**，调用它不执行函数体，而是返回一个生成器。每次 `next()` 执行到 `yield` 暂停并返回值。

```python
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

list(fibonacci(10))          # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

# yield from 委托给子生成器，常用于展平嵌套
def flatten(nested):
    for item in nested:
        if isinstance(item, (list, tuple)):
            yield from flatten(item)
        else:
            yield item

list(flatten([1, [2, [3, 4]], 5]))   # [1, 2, 3, 4, 5]
```

> 生成器是"一次性"的，遍历完就空了，需要重新生成。

## 三、生成器表达式 vs 列表推导式

```python
[x*x for x in range(10)]     # 列表推导式：立即求值，占内存
(x*x for x in range(10))     # 生成器表达式：惰性求值，省内存
```

10 万元素时，列表可能占 ~800KB，而生成器只占固定 ~200 字节（与元素数无关）。处理大数据流时优先用生成器表达式。

## 四、无限生成器与管道组合

生成器天然支持"无限序列"，配合 `itertools.islice` 等工具做管道：

```python
def natural_numbers(start=1):
    n = start
    while True:
        yield n
        n += 1

nums = natural_numbers()                  # 1,2,3,...
evens = (n for n in nums if n % 2 == 0)   # 过滤
squares = (n*n for n in evens)            # 映射
import itertools
list(itertools.islice(squares, 5))        # [4, 16, 36, 64, 100]
```

## 五、装饰器原理

### 5.1 函数是一等公民 + 闭包

```python
def make_multiplier(factor):
    def multiply(x):          # 内层函数捕获 factor，形成闭包
        return x * factor
    return multiply

double = make_multiplier(2)
double(5)                     # 10
```

### 5.2 装饰器语法糖 @

`@timer` 等价于 `func = timer(func)`：

```python
import time, functools

def timer(func):
    @functools.wraps(func)    # 保留原函数 __name__/__doc__
    def wrapper(*args, **kwargs):
        t0 = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} 耗时 {time.perf_counter()-t0:.6f}s")
        return result
    return wrapper

@timer
def slow():
    time.sleep(0.1)
```

### 5.3 带参数装饰器（三层嵌套）

```python
def retry(times=3, delay=0.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for i in range(1, times+1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if i == times:
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator

@retry(times=3, delay=0.5)
def flaky(): ...
```

### 5.4 类装饰器

利用 `__call__` 让实例像函数一样可调用：

```python
class CallCounter:
    def __init__(self, func):
        self.func = func
        self.count = 0
        functools.update_wrapper(self, func)
    def __call__(self, *args, **kwargs):
        self.count += 1
        return self.func(*args, **kwargs)

@CallCounter
def greet(name): return f"Hi {name}"
```

## 六、functools 常用工具

| 工具 | 作用 | 示例 |
| ---- | ---- | ---- |
| `lru_cache` | 缓存函数结果，加速重复调用 | `@functools.lru_cache(maxsize=128)` |
| `wraps` | 装饰器中保留原函数元信息 | `@functools.wraps(func)` |
| `partial` | 固定部分参数生成新函数 | `double = functools.partial(mul, 2)` |
| `reduce` | 累积应用二元函数 | `functools.reduce(lambda a,b: a+b, [1,2,3,4])` → 10 |
| `singledispatch` | 按第一个参数类型分派 | `@fun.register(int)` |

```python
@functools.lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n-1) + fib(n-2)
fib(50)                       # 瞬间出结果
fib.cache_info()              # 查看命中情况
```

## 七、itertools 常用工具

| 工具 | 作用 |
| ---- | ---- |
| `chain(*iters)` | 串联多个可迭代对象 |
| `count(start, step)` | 无限计数 |
| `cycle(iterable)` | 无限循环 |
| `islice(it, stop)` | 切片（用于截断无限迭代器） |
| `groupby(it, key)` | 按连续相同 key 分组（**需先排序**） |
| `starmap(fn, iter)` | 解包参数调用 |
| `product(*iters, repeat)` | 笛卡尔积 |
| `combinations(it, r)` | 组合 |
| `permutations(it, r)` | 排列 |

```python
import itertools
list(itertools.chain([1,2], [3,4]))          # [1,2,3,4]
list(itertools.islice(itertools.count(10,2), 5))  # [10,12,14,16,18]

# groupby 只对连续相同 key 分组，必须先按 key 排序
data = sorted([("一班","张三"),("二班","王五"),("一班","李四")], key=lambda x: x[0])
for cls, members in itertools.groupby(data, key=lambda x: x[0]):
    print(cls, [m[1] for m in members])
```

## 八、运行方式

```powershell
cd d:\python-learning\08-iterators-generators-decorators
uv run demo.py          # 运行示例
uv run exercises.py     # 运行练习（先填 TODO）
```

## 练习

见 [exercises.py](exercises.py)，共 4 题：

1. 实现自定义迭代器 `Countdown`（倒计时）
2. 用生成器实现分块读取 `chunked_reader`（模拟读大文件）
3. 写一个限流装饰器 `rate_limit`
4. 用 `lru_cache` 优化爬虫模拟 `fetch`
