"""课程 12 · 测试与调试 练习

完成下面的 4 个 TODO，然后用 uv run 验证：
    uv run exercises.py

只用标准库（unittest / logging / unittest.mock），无需安装任何第三方包。

练习目标：
    1. 为一个 LeetCode 风格函数写 unittest 用例（含异常用例）
    2. 配置 logging 同时输出到文件和控制台（不同等级）
    3. 用 mock.patch 模拟网络请求函数，测试依赖它的上层逻辑
    4. 写一个带参数化的断言函数（用 subTest 或循环 + assert）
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
# 练习 1：为一个 LeetCode 风格函数写 unittest 用例
# ============================================================
def two_sum(nums: list[int], target: int) -> list[int]:
    """返回两个下标，使对应元素之和等于 target。

    LeetCode 经典题。假设恰好有一个解，且同一元素不能重复使用。
    例如 two_sum([2, 7, 11, 15], 9) -> [0, 1]
    """
    seen: dict[int, int] = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    raise ValueError("无解")


class TestTwoSum(unittest.TestCase):
    """TODO 1：为 two_sum 编写单元测试。

    要求至少覆盖：
      - 正常用例：two_sum([2, 7, 11, 15], 9) == [0, 1]
      - 多组数据（用 subTest）：[(3,2,4),6]->[1,2]、([3,3],6)->[0,1]
      - 异常用例：two_sum([1,2,3], 100) 抛 ValueError
    提示：
      - 正常用例用 self.assertEqual
      - 多组数据用 for + self.subTest
      - 异常用例用 with self.assertRaises(ValueError)

    注意：每个方法的 self.fail("TODO ...") 是占位符，实现后请删除它。
    """

    def test_normal_case(self):
        # ===== 在下方写代码（用 assertEqual 验证 two_sum([2,7,11,15], 9) == [0,1]）=====
        self.fail("TODO 未实现：用 assertEqual 验证 two_sum([2,7,11,15], 9) == [0,1]")
        # ===== 结束 =====

    def test_multiple_cases_with_subtest(self):
        cases = [
            ([2, 7, 11, 15], 9, [0, 1]),
            ([3, 2, 4], 6, [1, 2]),
            ([3, 3], 6, [0, 1]),
        ]
        # ===== 在下方写代码（遍历 cases，用 with self.subTest 断言每组）=====
        self.fail("TODO 未实现：用 subTest 循环断言多组数据")
        # ===== 结束 =====

    def test_no_solution_raises(self):
        # ===== 在下方写代码（用 with self.assertRaises(ValueError) 验证无解抛异常）=====
        self.fail("TODO 未实现：用 assertRaises 验证 two_sum([1,2,3], 100) 抛 ValueError")
        # ===== 结束 =====


# ============================================================
# 练习 2：配置 logging 同时输出到文件和控制台
# ============================================================
def setup_my_logger(log_file: str = "my_app.log") -> logging.Logger:
    """TODO 2：配置并返回一个名为 "my_logger" 的 logger。

    要求：
      - logger 等级设为 DEBUG（总开关）
      - 控制台 Handler：等级 INFO（INFO 及以上输出到控制台）
      - 文件 Handler：等级 DEBUG（DEBUG 及以上写入文件）
      - Formatter 格式："%(asctime)s | %(levelname)-8s | %(message)s"
      - 返回的 logger 不能重复添加 handler（多次调用要安全）
    返回：配置好的 logging.Logger 对象
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return logging.getLogger("my_logger")


# ============================================================
# 练习 3：用 mock.patch 模拟网络请求函数
# ============================================================
def fetch_user_info(user_id: int) -> dict:
    """模拟从远程 API 获取用户信息（真实环境会发 HTTP 请求）。

    测试时不应该真的发请求，所以本函数故意抛异常，
    你需要用 mock.patch 把它替换成假实现来测试上层逻辑。
    """
    raise RuntimeError("真实网络请求未实现，测试时应被 mock 替换")


def get_user_greeting(user_id: int) -> str:
    """依赖 fetch_user_info 的上层函数。

    业务逻辑：根据用户信息生成问候语。
      - 名字首字母大写
      - 18 岁及以上返回 "Hello, {Name} (adult)"
      - 18 岁以下返回 "Hello, {Name} (minor)"
    """
    info = fetch_user_info(user_id)
    name = info["name"].capitalize()
    age = info["age"]
    if age >= 18:
        return f"Hello, {name} (adult)"
    return f"Hello, {name} (minor)"


class TestUserGreeting(unittest.TestCase):
    """TODO 3：用 @patch 替换 fetch_user_info，测试 get_user_greeting。

    要求：
      - test_adult_greeting：mock 返回 {"name":"alice","age":20}，
        断言 get_user_greeting(1) == "Hello, Alice (adult)"
      - test_minor_greeting：mock 返回 {"name":"bob","age":15}，
        断言 get_user_greeting(2) == "Hello, Bob (minor)"
      - 两个测试都用 @patch("__main__.fetch_user_info") 装饰
      - mock 的 return_value 设为对应的字典
    提示：@patch 装饰器会把 mock 作为参数注入到测试方法末尾。

    注意：每个方法的 self.fail("TODO ...") 是占位符，实现后请删除它，
    并在方法上方加上 @patch("__main__.fetch_user_info") 装饰器。
    """

    def test_adult_greeting(self):
        # ===== 在下方写代码（记得在方法上方加 @patch 装饰器）=====
        self.fail("TODO 未实现：加 @patch 装饰器，mock 返回成人信息并断言")
        # ===== 结束 =====

    def test_minor_greeting(self):
        # ===== 在下方写代码（记得在方法上方加 @patch 装饰器）=====
        self.fail("TODO 未实现：加 @patch 装饰器，mock 返回未成年信息并断言")
        # ===== 结束 =====


# ============================================================
# 练习 4：写一个带参数化的断言函数
# ============================================================
def classify_number(n: int) -> str:
    """对数字分类。返回 "positive"/"zero"/"negative"。"""
    if n > 0:
        return "positive"
    if n < 0:
        return "negative"
    return "zero"


def run_parametrized_assertions() -> int:
    """TODO 4：用循环 + assert 对 classify_number 做参数化测试。

    要求：
      - 给定一组 (输入, 期望输出) 数据：
        [(5, "positive"), (-3, "negative"), (0, "zero"),
         (100, "positive"), (-1, "negative")]
      - 循环遍历，对每组用 assert 验证 classify_number(n) == expected
      - 全部通过返回 5（验证的数量），有失败则抛 AssertionError
      - 注意：这是普通函数（非 unittest），直接用 Python 内置 assert
    返回：通过的断言数量（应为 5）
    """
    cases = [
        (5, "positive"),
        (-3, "negative"),
        (0, "zero"),
        (100, "positive"),
        (-1, "negative"),
    ]
    passed = 0
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return passed


# ============================================================
# 自动验证 + 友好提示
# ============================================================
def check_exercises() -> None:
    """运行所有练习并给出反馈。未完成时给出友好提示且不崩溃。"""
    print("=" * 60)
    print("课程 12 · 练习验证")
    print("=" * 60)

    # --- 练习 1：跑 unittest 用例 ---
    print("\n[练习 1] two_sum 的 unittest 用例")
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestTwoSum)
    runner = unittest.TextTestRunner(verbosity=2, stream=sys.stdout)
    result1 = runner.run(suite)
    fail_count_1 = len(result1.failures) + len(result1.errors)
    if result1.testsRun == 0 or fail_count_1 > 0:
        print(f"  ⚠️ 练习 1 未完成或有失败用例（失败/错误 {fail_count_1} 个，参考 TODO 提示）")
    else:
        print(f"  ✅ 练习 1 完成（{result1.testsRun} 个用例全部通过）")

    # --- 练习 2：检查 logger 配置 ---
    print("\n[练习 2] logging 同时输出到文件和控制台")
    try:
        log_file = "my_app.log"
        if os.path.exists(log_file):
            os.remove(log_file)
        # 清掉可能残留的 handler，避免上一次配置干扰判断
        existing = logging.getLogger("my_logger")
        existing.handlers.clear()
        logger = setup_my_logger(log_file)
        logger.debug("debug-msg")
        logger.info("info-msg")
        logger.warning("warn-msg")

        # 检查：logger 有 2 个 handler
        handler_count = len(logger.handlers)
        # 检查：文件里应有 debug-msg（DEBUG 级写入文件）
        file_has_debug = False
        if os.path.exists(log_file):
            with open(log_file, "r", encoding="utf-8") as f:
                file_has_debug = "debug-msg" in f.read()

        if handler_count >= 2 and file_has_debug:
            print(f"  ✅ 练习 2 完成（handler 数={handler_count}，文件含 DEBUG 日志）")
        else:
            print(f"  ⚠️ 练习 2 未达标（handler 数={handler_count}，文件含 DEBUG={file_has_debug}）")
    except Exception as e:
        print(f"  ⚠️ 练习 2 出错：{type(e).__name__}: {e}")

    # --- 练习 3：跑 mock 测试用例 ---
    print("\n[练习 3] mock.patch 模拟网络请求")
    suite3 = unittest.TestLoader().loadTestsFromTestCase(TestUserGreeting)
    result3 = unittest.TextTestRunner(verbosity=2, stream=sys.stdout).run(suite3)
    fail_count_3 = len(result3.failures) + len(result3.errors)
    if result3.testsRun == 0 or fail_count_3 > 0:
        print(f"  ⚠️ 练习 3 未完成或有失败用例（失败/错误 {fail_count_3} 个，参考 TODO 提示）")
    else:
        print(f"  ✅ 练习 3 完成（{result3.testsRun} 个用例全部通过）")

    # --- 练习 4：参数化断言 ---
    print("\n[练习 4] 带参数化的断言函数")
    try:
        passed = run_parametrized_assertions()
        if passed == 5:
            print(f"  ✅ 练习 4 完成（{passed} 个断言全部通过）")
        else:
            print(f"  ⚠️ 练习 4 未达标（返回 {passed}，期望 5）")
    except AssertionError as e:
        print(f"  ⚠️ 练习 4 有断言失败：{e}")
    except Exception as e:
        print(f"  ⚠️ 练习 4 出错：{type(e).__name__}: {e}")

    print("\n🎉 全部练习执行完毕（检查上面的 ✅/⚠️ 标记）。")


def main() -> None:
    check_exercises()


if __name__ == "__main__":
    main()
