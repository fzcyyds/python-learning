# 课程 12 · 测试与调试：unittest / logging / pdb / mock

代码写完只是开始——**怎么保证它是对的？怎么在改代码时不把旧的弄坏？怎么在出 bug 时快速定位？** 这一课回答这三个问题，核心工具是 Python 标准库自带的 `unittest`、`logging`、`pdb` 和 `unittest.mock`。

本课程只用标准库，无需任何第三方依赖。`pytest` 作为对比在 README 中讲解，并给出用 `uv` 运行它的命令。

## 学习目标

- 理解**为什么要测试**：回归保护、重构信心、活文档
- 用 `unittest` 写测试：`TestCase`、断言、`setUp`/`tearDown`、`setUpClass`、测试发现
- 对比 `pytest` 的核心特性：`assert` 语句、`fixture`、`parametrize`、`mark`、`conftest.py`，并会用 `uv` 运行 pytest
- 了解 **TDD**（测试驱动开发）流程
- 了解**测试覆盖率**概念，会用 `uvx pytest --cov`
- 用 `logging` 模块实战：`basicConfig`、5 个等级、`Handler`、`Formatter`、文件日志、模块级 logger
- 用 `print` / `logging` / `pdb` / IDE 断点调试
- 掌握常见调试技巧：二分法、最小复现、异常追踪
- 用 `unittest.mock.patch` 替换依赖（网络请求）做隔离测试

## 一、为什么要测试

### 1.1 没有测试的世界

你写了个函数，手动跑一遍"看起来对"，就上线了。三个月后你改了点东西，又手动跑一遍——但你**记不清**所有该跑的路径，于是漏掉一个边界条件，线上炸了。

### 1.2 测试的价值

- **回归保护**：以后改代码时，老测试会自动告诉你"你把这个功能改坏了"。代码越多、生命周期越长，这价值越大。
- **重构信心**：有测试兜底，你才敢大刀阔斧重构；没测试，改一行都心虚。
- **活文档**：测试用例就是"代码应该怎么用"的可执行示例，比注释可靠。
- **设计反馈**：一个函数很难写测试，往往说明它依赖太多、职责太杂——测试在倒逼你写出更好的设计。

> 一句话：**测试是给未来的自己（和同事）买的保险**。

## 二、unittest 框架

`unittest` 是 Python 标准库自带的测试框架，开箱即用，无需安装。

### 2.1 TestCase 与断言

继承 `unittest.TestCase`，每个以 `test_` 开头的方法就是一个测试用例：

```python
import unittest

def add(a, b):
    return a + b

class TestAdd(unittest.TestCase):
    def test_add_int(self):
        self.assertEqual(add(1, 2), 3)         # 相等

    def test_add_float(self):
        self.assertAlmostEqual(add(0.1, 0.2), 0.3, places=7)  # 浮点近似

    def test_bool(self):
        self.assertTrue(add(1, 1) == 2)        # 真
        self.assertFalse(add(1, 1) == 3)       # 假

    def test_raises(self):
        with self.assertRaises(ZeroDivisionError):   # 验证抛异常
            1 / 0
```

常用断言一览：

| 断言 | 含义 |
|------|------|
| `assertEqual(a, b)` | `a == b` |
| `assertNotEqual(a, b)` | `a != b` |
| `assertTrue(x)` / `assertFalse(x)` | `bool(x)` 为 True/False |
| `assertIs(a, b)` / `assertIsNot` | `a is b` |
| `assertIn(a, b)` / `assertNotIn` | `a in b` |
| `assertIsNone(x)` / `assertIsNotNone` | `x is None` |
| `assertAlmostEqual(a, b)` | 浮点近似相等 |
| `assertRaises(Exc, func, *args)` | 验证抛指定异常 |
| `assertRaisesRegex(Exc, r"pattern")` | 抛异常且消息匹配正则 |

### 2.2 setUp / tearDown / setUpClass / tearDownClass

测试常需要"准备数据"和"清理现场"，用 fixture 方法：

```python
class TestDB(unittest.TestCase):
    def setUp(self):
        """每个测试方法前跑一次：准备一个干净的计算器。"""
        self.calc = Calculator()

    def tearDown(self):
        """每个测试方法后跑一次：清理（如关连接、删临时文件）。"""
        pass

    @classmethod
    def setUpClass(cls):
        """整个类开始前只跑一次：昂贵的初始化（连数据库、加载模型）。"""
        cls.db = connect_test_db()

    @classmethod
    def tearDownClass(cls):
        """整个类结束后只跑一次。"""
        cls.db.close()
```

- `setUp`/`tearDown`：**方法级**，每个 `test_` 方法前后各一次。
- `setUpClass`/`tearDownClass`：**类级**，整个类只一次，适合昂贵初始化。

### 2.3 子测试 subTest

同一个方法里跑多组数据，一组失败不影响后续：

```python
class TestAddMany(unittest.TestCase):
    def test_cases(self):
        cases = [(1, 2, 3), (10, -5, 5), (100, 200, 300)]
        for a, b, expected in cases:
            with self.subTest(a=a, b=b, expected=expected):
                self.assertEqual(add(a, b), expected)
```

没有 `subTest`，循环里第一个失败就会中断，后面看不到。

### 2.4 测试发现

不必手动列出所有用例，`TestLoader` 自动收集：

```python
loader = unittest.TestLoader()
suite = loader.loadTestsFromModule(sys.modules[__name__])  # 加载本模块
runner = unittest.TextTestRunner(verbosity=2)
runner.run(suite)
```

命令行也能跑（自动发现 `test*.py` 文件）：

```powershell
uv run python -m unittest discover      # 发现当前目录
uv run python -m unittest test_my.py    # 跑指定模块
```

### 2.5 在脚本里调用 unittest.main

在普通脚本里直接调 `unittest.main()` 会 `sys.exit()`，可能杀掉进程。用 `exit=False` 避免：

```python
if __name__ == "__main__":
    unittest.main(argv=[''], exit=False, verbosity=2)
```

## 三、pytest 对比（README 讲解）

`pytest` 是第三方框架，比 `unittest` 更简洁强大，是 Python 社区事实标准。本课程 `demo.py` 用标准库 `unittest`，这里对比讲解 pytest。

### 3.1 用 uv 运行 pytest 的两种方式

**方式 A：临时运行（不写进项目依赖）**

```powershell
uvx pytest                  # 用 uvx 临时拉取并运行 pytest
uvx pytest demo.py          # 跑指定文件
uvx pytest -v               # 详细模式
```

`uvx` = uv tool run，临时执行命令行工具，不污染项目环境。

**方式 B：作为开发依赖安装后运行**

```powershell
uv add --dev pytest         # 加到 [tool.uv.dev-dependencies]
uv run pytest               # 在项目环境里跑
uv run pytest -v
```

### 3.2 pytest 核心：assert 语句

pytest 不需要 `self.assertEqual`，**直接用 Python 的 `assert`**，失败时它会智能断言重写，输出 diff：

```python
# test_calc.py
def test_add():
    assert add(1, 2) == 3
    assert add(0.1, 0.2) == 0.3   # 失败时会显示两边值

def test_divide_by_zero():
    import pytest
    with pytest.raises(ZeroDivisionError):
        1 / 0
```

### 3.3 fixture：测试的前置数据

```python
import pytest

@pytest.fixture
def calc():
    return Calculator()       # 每个用例拿一个新实例

def test_add(calc):           # 函数参数名 = fixture 名
    assert calc.add(1, 2) == 3

@pytest.fixture(scope="module")   # 整个模块只创建一次
def db():
    db = connect()
    yield db                   # yield 之后的代码 = tearDown
    db.close()
```

`scope` 可选 `function`（默认）/`class`/`module`/`package`/`session`。

### 3.4 parametrize：参数化测试

```python
@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (10, -5, 5),
    (100, 200, 300),
])
def test_add(a, b, expected):
    assert add(a, b) == expected
```

一组数据 = 一个独立测试用例，输出里会单独列出。比 unittest 的 `subTest` 更清晰。

### 3.5 mark：标记测试

```python
@pytest.mark.slow
def test_big_dataset():
    ...

@pytest.mark.skip(reason="还没实现")
def test_future():
    ...

# 命令行选择
uv run pytest -m "not slow"      # 跑所有不带 slow 标记的
```

### 3.6 conftest.py：共享 fixture

在测试目录放一个 `conftest.py`，里面定义的 fixture 对所有测试文件自动可见，无需 import：

```python
# conftest.py
import pytest

@pytest.fixture
def sample_list():
    return [1, 2, 3]
```

任何 `test_*.py` 都能直接 `def test_x(sample_list): ...` 使用它。

### 3.7 unittest vs pytest 速查

| 特性 | unittest | pytest |
|------|----------|--------|
| 断言 | `self.assertEqual(a,b)` | `assert a == b` |
| 异常 | `with self.assertRaises(E)` | `with pytest.raises(E)` |
| 前置 | `setUp`/`tearDown` | `@pytest.fixture` |
| 参数化 | `subTest` 循环 | `@pytest.mark.parametrize` |
| 发现 | `python -m unittest discover` | `pytest`（自动） |
| 标记 | 无（标准库） | `@pytest.mark.xxx` |
| 依赖 | 标准库 | 第三方 |
| 安装 | 不用 | `uv add --dev pytest` |

## 四、TDD 测试驱动开发

TDD（Test-Driven Development）的节奏是"红-绿-重构"：

1. **红**：先写一个**失败的测试**（描述你要的功能，但功能还没实现）。
2. **绿**：写**最少的代码**让测试通过（哪怕写得丑）。
3. **重构**：在测试保护下，把代码改干净（测试仍绿）。

```python
# 1. 红：先写测试
def test_fizzbuzz():
    assert fizzbuzz(1) == "1"
    assert fizzbuzz(3) == "Fizz"
    assert fizzbuzz(5) == "Buzz"
    assert fizzbuzz(15) == "FizzBuzz"

# 2. 绿：实现 fizzbuzz 让测试过
def fizzbuzz(n):
    if n % 15 == 0: return "FizzBuzz"
    if n % 3 == 0: return "Fizz"
    if n % 5 == 0: return "Buzz"
    return str(n)

# 3. 重构：提取常量、简化逻辑（测试仍过）
```

TDD 的好处：测试先行逼你想清楚接口和边界，写完即有覆盖率。

## 五、测试覆盖率 coverage

**覆盖率**（coverage）= 测试运行时**实际执行**的代码行数 / 总行数。是衡量测试充分性的指标（不是质量保证）。

### 5.1 用 uv 跑覆盖率

```powershell
# 临时运行（不装进项目）
uvx pytest --cov=my_module --cov-report=term-missing

# 装进项目
uv add --dev pytest pytest-cov
uv run pytest --cov=my_module --cov-report=term-missing
uv run pytest --cov=my_module --cov-report=html   # 生成 htmlcov/ 目录
```

`--cov=my_module` 指定统计哪个模块，`--cov-report=term-missing` 在终端显示**未覆盖的行号**，`html` 生成可视化报告。

> 注意：100% 覆盖率不等于没 bug——未测的输入组合、并发问题都测不到。覆盖率是下限，不是上限。

## 六、logging 模块实战

`print` 适合临时调试，**正式代码用 `logging`**：可分级、可写文件、可格式化、可关掉。

### 6.1 basicConfig 快速上手

```python
import logging
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s %(levelname)s %(message)s",
)
logging.debug("调试信息")
logging.info("常规信息")
logging.warning("警告")
logging.error("错误")
logging.critical("严重错误")
```

### 6.2 五个等级

等级从低到高，设置了某个等级就只输出**该等级及以上**：

| 等级 | 数值 | 用途 |
|------|------|------|
| `DEBUG` | 10 | 详细调试信息 |
| `INFO` | 20 | 常规运行信息 |
| `WARNING` | 30 | 警告（默认等级） |
| `ERROR` | 40 | 出错了 |
| `CRITICAL` | 50 | 严重错误，程序可能无法继续 |

### 6.3 Handler + Formatter：控制台 + 文件

`basicConfig` 是快捷方式，更灵活的做法是**手动配置 logger + 多个 Handler**：

```python
logger = logging.getLogger("my_app")     # 模块级 logger
logger.setLevel(logging.DEBUG)            # 总开关

fmt = logging.Formatter("%(asctime)s | %(levelname)-8s | %(message)s")

# 控制台：只看 WARNING 及以上（避免噪音）
ch = logging.StreamHandler()
ch.setLevel(logging.WARNING)
ch.setFormatter(fmt)
logger.addHandler(ch)

# 文件：记录 DEBUG 及以上（排查用）
fh = logging.FileHandler("app.log", encoding="utf-8")
fh.setLevel(logging.DEBUG)
fh.setFormatter(fmt)
logger.addHandler(fh)

logger.debug("只在文件里")
logger.warning("控制台和文件都有")
```

### 6.4 模块级 logger 的最佳实践

每个模块顶部写：

```python
import logging
logger = logging.getLogger(__name__)   # __name__ = 模块名
logger.info("...")
```

- 用 `__name__` 当 logger 名，天然形成**层级**（如 `mypkg.api.user`），可统一控制 `mypkg` 的等级。
- 不要直接用 `logging.info(...)`（root logger），容易污染第三方库日志。

### 6.5 logging vs print

| 场景 | 用 print | 用 logging |
|------|----------|------------|
| 临时调试后删掉 | ✅ |  |
| 长期运行日志 |  | ✅ 可写文件、自动轮转 |
| 分等级输出 |  | ✅ DEBUG/INFO/... |
| 生产环境关掉 |  | ✅ 一行配置改等级 |
| 格式化时间/模块 |  | ✅ Formatter |

## 七、调试方法

### 7.1 print 调试

最简单直接，在关键节点打印变量：

```python
def process(data):
    print(f"[debug] data in: {data}")      # 临时
    result = transform(data)
    print(f"[debug] result: {result}")     # 临时
    return result
```

缺点：用完要删；不能分级；不能写文件。**适合一次性排查**。

### 7.2 logging 调试

把临时 print 换成 `logger.debug(...)`，排查完不用删——把等级调高就静默了：

```python
logger.debug("进入 process，data=%s", data)
# 排查完，把 logger 等级调到 INFO，debug 自动消失
```

### 7.3 pdb：交互式调试器

Python 3.7+ 内置 `breakpoint()`，直接在代码里写一行：

```python
def buggy(x):
    y = x * 2
    breakpoint()      # 程序运行到这会暂停，进入 (Pdb) 交互
    z = y + 1
    return z
```

进入 `(Pdb)` 提示符后，常用命令：

| 命令 | 缩写 | 作用 |
|------|------|------|
| `next` | `n` | 执行下一行，**不进入**函数 |
| `step` | `s` | 执行下一行，**进入**函数 |
| `continue` | `c` | 继续运行到下一个断点 |
| `print expr` | `p expr` | 打印表达式的值 |
| `list` | `l` | 列出当前代码上下文 |
| `break 42` | `b 42` | 在第 42 行设断点 |
| `break func` | `b func` | 在函数 func 入口设断点 |
| `where` | `w` | 显示调用栈 |
| `quit` | `q` | 退出调试器 |

也可以命令行启动：`uv run python -m pdb demo.py`。

### 7.4 IDE 断点

VS Code / PyCharm 在行号左边点一下设断点，按 F5 调试运行：可以看变量、调用栈、条件断点、watch 表达式。比 pdb 友好，适合复杂场景。

### 7.5 常见调试技巧

- **二分法**：bug 不知道在哪？注释掉一半代码，看还复不复现——复现就在剩下一半，不复现就在注释那半。快速缩小范围。
- **最小复现**：剥掉无关代码，留下能**稳定触发** bug 的最小例子。能复现就能修。
- **异常追踪**：读完整 traceback，从**最后一行往上看**调用栈，定位到你自己代码的那一层。
- **橡皮鸭调试**：对着同事（或一只橡皮鸭）逐行讲解你的代码，讲到一半常常自己发现问题。

## 八、mock：隔离依赖

测试要**快**和**稳**。但有些依赖又慢又不稳：网络请求、数据库、当前时间、随机数。`unittest.mock` 让你**把这些依赖替换成假实现**。

### 8.1 unittest.mock.patch

```python
from unittest.mock import patch

def fetch_price(product):
    # 真实环境会发 HTTP 请求
    import requests
    r = requests.get(f"https://api.example.com/price/{product}")
    return r.json()

def get_discounted_price(product, discount):
    data = fetch_price(product)
    return data["price"] * (1 - discount)

class TestDiscount(unittest.TestCase):
    @patch("__main__.fetch_price")
    def test_discount(self, mock_fetch):
        # 安排：让假的 fetch_price 返回固定数据
        mock_fetch.return_value = {"price": 100.0}
        # 执行
        result = get_discounted_price("book", 0.2)
        # 断言：100 * 0.8 = 80
        self.assertEqual(result, 80.0)
        # 还能验证 fetch_price 被正确调用
        mock_fetch.assert_called_once_with("book")
```

`@patch("模块.函数")` 把指定函数替换成 `MagicMock`，作为参数注入测试方法。这样：

- 不发真实网络请求（快、稳、免费）
- 能控制返回值（测试各种分支：正常/空/异常）
- 能验证调用次数和参数（验证高层逻辑调对了底层）

### 8.2 patch 的两种用法

```python
# 1. 装饰器：自动注入
@patch("mymodule.func")
def test(self, mock_func):
    mock_func.return_value = 42
    ...

# 2. 上下文管理器：精确控制作用域
def test(self):
    with patch("mymodule.func") as mock_func:
        mock_func.return_value = 42
        ...
```

### 8.3 patch 查找路径

`@patch("a.b.c")` 替换的是"在 a.b 模块里叫 c 的名字"，**不是 c 定义的地方**。这点容易踩坑：如果 b 模块 `from c import func`，要 patch `b.func` 而不是 `c.func`——patch 的是**使用方**持有的引用。

## 运行方式

```powershell
cd d:\python-learning\12-testing
uv run demo.py
```

> 本课程**只依赖标准库**（unittest / logging / pdb / unittest.mock），无需 `uv init` / `uv add`，`uv run` 会用 uv 托管的 Python（3.12.13）直接运行。

预期输出：
- logging 多等级演示（控制台只显示 WARNING 及以上，5 条全写入 `app.log`）
- 调试技巧说明（pdb 常用命令、二分法/最小复现/异常追踪）
- unittest 测试套件运行结果（多个 `test_*` 用例，全部 OK）
- 测试结果汇总（运行数、成功、失败、错误）

想试 pytest（可选）：

```powershell
uvx pytest demo.py -v       # 临时运行 pytest 跑 demo.py
# 或
uv add --dev pytest && uv run pytest -v
```

## 练习

见 [exercises.py](exercises.py)，按提示完成 4 个 TODO：
1. 为 LeetCode 风格函数 `two_sum` 写 unittest 用例（含 `subTest` 多组数据 + `assertRaises` 异常用例）
2. 配置 logging 同时输出到文件和控制台（控制台 INFO 级、文件 DEBUG 级）
3. 用 `@patch` 模拟网络请求函数 `fetch_user_info`，测试 `get_user_greeting` 的成人/未成年分支
4. 写一个带参数化的断言函数（循环 + `assert` 验证 `classify_number`）

验证：`uv run exercises.py`，看 ✅/⚠️ 标记。
