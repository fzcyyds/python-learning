"""课程 12 · 测试与调试 示例代码

运行方式（确保在 12-testing 目录下）：
    uv run demo.py

本脚本只用标准库（unittest / logging / pdb / unittest.mock），演示：
  1. 被测模块：Calculator + string_utils
  2. unittest 测试用例：TestCase、断言、setUp/tearDown、setUpClass、子测试
  3. 测试发现：TestLoader 自动收集用例
  4. logging 多等级输出到控制台 + 文件
  5. 模块级 logger 与 Formatter/Handler
  6. mock.patch 替换函数（模拟网络请求）
  7. 调试技巧演示：print 调试、logging 调试、breakpoint() 说明
"""
from __future__ import annotations

import sys
import os
import logging
import unittest
from unittest.mock import patch

# Windows 控制台默认 GBK，强制 UTF-8 避免中文/emoji 报错
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# ============================================================
# 一、被测模块：Calculator（业务代码）
# ============================================================
class Calculator:
    """一个简单的计算器，演示可测试的纯函数式设计。"""

    def add(self, a: float, b: float) -> float:
        return a + b

    def divide(self, a: float, b: float) -> float:
        """除法：b 为 0 时抛 ValueError。"""
        if b == 0:
            raise ValueError("除数不能为 0")
        return a / b

    def is_even(self, n: int) -> bool:
        """判断是否偶数。"""
        return n % 2 == 0


# ============================================================
# 一、被测模块：string_utils（业务代码）
# ============================================================
def reverse_string(s: str) -> str:
    """反转字符串。"""
    return s[::-1]


def capitalize_words(s: str) -> str:
    """把每个单词首字母大写；空字符串原样返回。"""
    if not s:
        return s
    return " ".join(word.capitalize() for word in s.split())


# ============================================================
# 二、一个会"联网"的函数（用来演示 mock）
# ============================================================
def fetch_price_from_api(product: str) -> dict:
    """模拟从远程 API 取价格（真实环境会发 HTTP 请求）。

    测试时不能真的发网络请求（慢、不稳定、烧钱），
    所以用 mock.patch 把它替换成一个假实现。
    """
    # 假装这里会 requests.get(...) —— 测试中我们要绕开它
    raise RuntimeError("真实网络请求未实现，测试时应被 mock 替换")


def get_discounted_price(product: str, discount: float) -> float:
    """依赖 fetch_price_from_api 的高层函数。

    业务逻辑：原价 * (1 - 折扣)
    """
    data = fetch_price_from_api(product)
    return data["price"] * (1 - discount)


# ============================================================
# 三、unittest 测试用例：Calculator
# ============================================================
class TestCalculator(unittest.TestCase):
    """Calculator 的单元测试。

    继承 unittest.TestCase，每个以 test_ 开头的方法都是一个测试用例。
    """

    def setUp(self):
        """每个测试方法运行前都会调用一次。"""
        self.calc = Calculator()

    def tearDown(self):
        """每个测试方法运行后都会调用一次（这里演示留空）。"""
        pass

    # --- 基本断言 ---
    def test_add(self):
        self.assertEqual(self.calc.add(1, 2), 3)
        self.assertEqual(self.calc.add(-1, 1), 0)
        self.assertEqual(self.calc.add(0, 0), 0)

    def test_add_floats(self):
        # 浮点数比较要注意精度，用 assertAlmostEqual
        self.assertAlmostEqual(self.calc.add(0.1, 0.2), 0.3, places=7)

    def test_is_even(self):
        self.assertTrue(self.calc.is_even(4))
        self.assertFalse(self.calc.is_even(7))
        self.assertTrue(self.calc.is_even(0))

    # --- 异常断言 ---
    def test_divide_normal(self):
        self.assertEqual(self.calc.divide(10, 2), 5.0)

    def test_divide_by_zero(self):
        # assertRaises 验证抛出了指定异常
        with self.assertRaises(ValueError) as ctx:
            self.calc.divide(1, 0)
        self.assertIn("除数", str(ctx.exception))   # 还能检查异常消息

    # --- 子测试：同一个方法里跑多组数据 ---
    def test_add_many_cases(self):
        """用 subTest 给每组数据独立判定，一组失败不影响后续。"""
        cases = [(1, 2, 3), (10, -5, 5), (100, 200, 300)]
        for a, b, expected in cases:
            with self.subTest(a=a, b=b, expected=expected):
                self.assertEqual(self.calc.add(a, b), expected)


class TestStringUtils(unittest.TestCase):
    """string_utils 的单元测试。"""

    def test_reverse_string(self):
        self.assertEqual(reverse_string("abc"), "cba")
        self.assertEqual(reverse_string(""), "")
        self.assertEqual(reverse_string("中文"), "文中")

    def test_capitalize_words(self):
        self.assertEqual(capitalize_words("hello world"), "Hello World")
        self.assertEqual(capitalize_words(""), "")
        self.assertEqual(capitalize_words("PYTHON"), "Python")


class TestCalculatorClassSetup(unittest.TestCase):
    """演示 setUpClass / tearDownClass（类级 fixture，整个类只跑一次）。"""

    @classmethod
    def setUpClass(cls):
        """整个测试类开始前跑一次，适合做昂贵的初始化。"""
        cls.shared_calc = Calculator()

    @classmethod
    def tearDownClass(cls):
        """整个测试类结束后跑一次。"""
        pass

    def test_shared_add(self):
        self.assertEqual(self.shared_calc.add(2, 3), 5)

    def test_shared_divide(self):
        self.assertEqual(self.shared_calc.divide(8, 2), 4.0)


# ============================================================
# 四、mock 测试：替换 fetch_price_from_api
# ============================================================
class TestDiscountedPrice(unittest.TestCase):
    """用 mock.patch 替换网络请求，验证 get_discounted_price 的业务逻辑。"""

    @patch("__main__.fetch_price_from_api")
    def test_get_discounted_price(self, mock_fetch):
        """@patch 把指定函数替换成 MagicMock，作为参数注入。"""
        # 安排：让 mock 返回一个假的价格数据
        mock_fetch.return_value = {"product": "book", "price": 100.0}

        # 执行
        result = get_discounted_price("book", discount=0.2)

        # 断言：100 * (1 - 0.2) = 80.0
        self.assertEqual(result, 80.0)
        # 还能断言 mock 被正确调用了一次，参数是 "book"
        mock_fetch.assert_called_once_with("book")

    @patch("__main__.fetch_price_from_api")
    def test_get_discounted_price_zero_discount(self, mock_fetch):
        mock_fetch.return_value = {"product": "pen", "price": 10.0}
        self.assertEqual(get_discounted_price("pen", discount=0.0), 10.0)


# ============================================================
# 五、测试发现：自动收集所有 TestCase
# ============================================================
def run_tests_with_loader() -> unittest.TestResult:
    """用 TestLoader 自动发现并运行本模块里所有 TestCase。"""
    print("\n--- unittest 自动发现并运行全部用例 ---")
    loader = unittest.TestLoader()
    # 加载本模块（__main__）里的所有测试用例
    suite = loader.loadTestsFromModule(sys.modules[__name__])
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    return result


# ============================================================
# 六、logging 实战：多等级 + 控制台 + 文件
# ============================================================
def setup_logging(log_file: str = "app.log") -> logging.Logger:
    """配置一个模块级 logger，同时输出到控制台和文件。

    关键点：
      - getLogger(__name__) 拿到模块级 logger，避免污染 root logger
      - setLevel(DEBUG) 决定能捕获的最低等级
      - Handler 决定输出到哪里，每个 Handler 有自己的 level
      - Formatter 决定输出格式
    """
    logger = logging.getLogger("demo_logger")
    logger.setLevel(logging.DEBUG)   # 总开关：DEBUG 及以上都处理

    # 避免重复添加 handler（多次调用时）
    if logger.handlers:
        return logger

    fmt = logging.Formatter(
        fmt="%(asctime)s | %(name)s | %(levelname)-8s | %(message)s",
        datefmt="%H:%M:%S",
    )

    # 1) 控制台 Handler：只看 WARNING 及以上，避免噪音
    console_handler = logging.StreamHandler(stream=sys.stdout)
    console_handler.setLevel(logging.WARNING)
    console_handler.setFormatter(fmt)
    logger.addHandler(console_handler)

    # 2) 文件 Handler：记录 DEBUG 及以上，方便排查
    file_handler = logging.FileHandler(log_file, mode="w", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(fmt)
    logger.addHandler(file_handler)

    return logger


def demo_logging() -> None:
    """演示 5 个日志等级的实际输出。"""
    print("\n" + "=" * 60)
    print("六、logging 实战：多等级 + 控制台 + 文件")
    print("=" * 60)
    logger = setup_logging("app.log")

    # 5 个等级：DEBUG < INFO < WARNING < ERROR < CRITICAL
    logger.debug("这是 DEBUG：详细的调试信息，只在文件里出现")
    logger.info("这是 INFO：常规运行信息，只在文件里出现")
    logger.warning("这是 WARNING：控制台和文件都会出现")
    logger.error("这是 ERROR：出错了，控制台和文件都会出现")
    logger.critical("这是 CRITICAL：严重错误，控制台和文件都会出现")

    print("\n  说明：控制台只显示了 WARNING 及以上（避免噪音）；")
    print("  但 5 条日志全部写入了 app.log 文件（含 DEBUG/INFO）。")
    print(f"  文件路径: {os.path.abspath('app.log')}")


# ============================================================
# 七、调试技巧演示
# ============================================================
def demo_debugging() -> None:
    """演示 print 调试 / logging 调试 / breakpoint() 说明。"""
    print("\n" + "=" * 60)
    print("七、调试技巧")
    print("=" * 60)

    # --- 1. print 调试：最直接，适合临时排查 ---
    print("\n[1] print 调试：在关键节点打印变量值")
    total = 0
    for i in range(3):
        total += i
        print(f"  [debug] i={i}, total={total}")   # 临时 print
    print(f"  最终 total={total}")

    # --- 2. logging 调试：可分级、可留线、可写文件 ---
    print("\n[2] logging 调试：用 DEBUG 等级留排查痕迹")
    logger = logging.getLogger("demo_logger")
    logger.debug("调试日志：这里计算了 total=%s", total)

    # --- 3. pdb 调试：交互式断点 ---
    print("\n[3] pdb 调试：在代码里写 breakpoint() 进入交互式调试器")
    print("    常用命令：")
    print("      n  (next)      —— 执行下一行，不进入函数")
    print("      s  (step)      —— 执行下一行，进入函数")
    print("      c  (continue)  —— 继续到下一个断点")
    print("      p  (print)     —— 打印变量值，如 p total")
    print("      l  (list)      —— 列出当前代码上下文")
    print("      b  (break)     —— 设置断点，如 b 42 或 b func")
    print("      q  (quit)      —— 退出调试器")
    print("    取消注释下面这行即可体验（注意会进入交互模式）：")
    print("      # breakpoint()   # 程序运行到这会暂停，进入 (Pdb) 提示符")

    # --- 4. 二分法 / 最小复现 / 异常追踪 ---
    print("\n[4] 常见调试技巧：")
    print("    - 二分法：bug 不知在哪？注释一半代码看是否还复现")
    print("    - 最小复现：剥掉无关代码，留下能稳定触发 bug 的最小例子")
    print("    - 异常追踪：读完整 traceback，从最后一行往上看调用栈")


def main() -> None:
    # 先演示 logging（独立、不依赖测试）
    demo_logging()

    # 再演示调试技巧
    demo_debugging()

    # 最后跑 unittest（用 TestLoader 显式发现，更可控）
    print("\n" + "=" * 60)
    print("运行 unittest 测试套件")
    print("=" * 60)
    result = run_tests_with_loader()

    # 汇总
    print("\n" + "=" * 60)
    print("测试结果汇总")
    print("=" * 60)
    print(f"  运行用例数: {result.testsRun}")
    print(f"  成功: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"  失败(Failures): {len(result.failures)}")
    print(f"  错误(Errors): {len(result.errors)}")
    if result.wasSuccessful():
        print("  ✅ 全部通过 (OK)")
    else:
        print("  ❌ 存在失败用例")

    print("\n✅ demo 运行完成。打开 exercises.py 完成 4 个练习。")


if __name__ == "__main__":
    main()
