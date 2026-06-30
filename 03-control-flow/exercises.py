"""课程 03 · 流程控制 练习

完成下面的 TODO，然后用 uv run 验证：
    uv run exercises.py

练习说明：
    - 每个函数里都有 TODO 标注，按提示写代码
    - main() 会自动用 assert 校验你的答案
    - 未完成时给出友好提示，不会因 AssertionError 而难看
    - 只允许使用标准库
"""
from __future__ import annotations

import sys

# Windows 控制台默认 GBK，强制 UTF-8 避免中文/emoji 报错
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# ============================================================
# 练习 1：判断闰年
# ============================================================
def exercise_1_is_leap_year(year: int) -> bool:
    """TODO 1：判断给定年份是否为闰年。

    规则：
        - 能被 4 整除但不能被 100 整除，或者能被 400 整除 -> 闰年
        - 其余为平年

    示例：
        exercise_1_is_leap_year(2000) -> True   # 能被 400 整除
        exercise_1_is_leap_year(1900) -> False  # 能被 100 但不能被 400
        exercise_1_is_leap_year(2024) -> True   # 能被 4 不能被 100
        exercise_1_is_leap_year(2023) -> False
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return False


# ============================================================
# 练习 2：打印菱形（返回由 * 组成的列表）
# ============================================================
def exercise_2_diamond(n: int) -> list[str]:
    """TODO 2：生成一个由 '*' 组成的菱形图案，返回每一行组成的列表。

    要求：
        - n 是菱形的"半高"（上半部分行数，含中间最长行），n >= 1
        - 上半部分：第 i 行（i=1..n）有 (2*i-1) 个星号，居中
        - 下半部分：从 n-1 行递减到 1 行，对称
        - 总共 2*n - 1 行
        - 每行用星号组成，左右用空格补齐到最大宽度（2*n-1）

    示例（n=3，共 5 行，最大宽度 5）：
        exercise_2_diamond(3) ->
          ['  *  ',
           ' *** ',
           '*****',
           ' *** ',
           '  *  ']

    提示：
        - 上半：for i in range(1, n+1): 星数 = 2*i-1，用 .center(2*n-1)
        - 下半：for i in range(n-1, 0, -1): 同样规则
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return []


# ============================================================
# 练习 3：统计字符频率（用字典推导式）
# ============================================================
def exercise_3_char_frequency(text: str) -> dict[str, int]:
    """TODO 3：统计字符串中每个字符出现的次数，返回 dict。

    要求：
        - 必须用【字典推导式】实现（一行表达式）
        - 不区分大小写（统一转小写统计）
        - 只统计字母和数字（用 isalnum 过滤），忽略空格和标点

    示例：
        exercise_3_char_frequency("Hello, World!")
            -> {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}
        exercise_3_char_frequency("AaA")
            -> {'a': 3}

    提示：
        lowered = text.lower()
        {ch: lowered.count(ch) for ch in lowered if ch.isalnum()}
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return {}


# ============================================================
# 练习 4：简易菜单 match-case
# ============================================================
def exercise_4_menu(choice: str) -> str:
    """TODO 4：用 match-case 实现一个简易菜单，返回对应操作的描述。

    要求（返回值必须严格匹配）：
        - choice == "1" -> "开始游戏"
        - choice == "2" -> "加载存档"
        - choice == "3" -> "设置"
        - choice == "4" -> "退出"
        - choice == "0" 或其它 -> "无效选项"

    必须使用 match-case 结构（不能用 if/elif 替代）。
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return "无效选项"


# ============================================================
# 练习 5：求小于 n 的所有质数
# ============================================================
def exercise_5_primes(n: int) -> list[int]:
    """TODO 5：返回所有小于 n 的质数列表（升序）。

    要求：
        - 用嵌套循环 + for-else 实现（演示内层 for-else 判定质数）
        - n <= 2 时返回空列表
        - 质数定义：大于 1 且只能被 1 和它本身整除

    示例：
        exercise_5_primes(2)  -> []
        exercise_5_primes(10) -> [2, 3, 5, 7]
        exercise_5_primes(20) -> [2, 3, 5, 7, 11, 13, 17, 19]

    提示：
        result = []
        for num in range(2, n):
            for div in range(2, num):
                if num % div == 0:
                    break
            else:
                result.append(num)   # 内层没 break，说明是质数
        return result
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return []


def main() -> None:
    print("== 练习 1：判断闰年 ==")
    try:
        cases = [(2000, True), (1900, False), (2024, True), (2023, False)]
        for y, expect in cases:
            got = exercise_1_is_leap_year(y)
            print(f"  {y} -> {got}")
            assert got == expect, f"{y} 应为 {expect}，得到 {got}"
        print("  ✅ 通过")
    except AssertionError as e:
        print(f"  ❌ 未通过：{e}")
        print("  提示：能被 400 整除，或（能被 4 且不能被 100 整除）")
        return

    print("\n== 练习 2：打印菱形 ==")
    try:
        r2 = exercise_2_diamond(3)
        for line in r2:
            print(f"  |{line}|")
        expect2 = ["  *  ", " *** ", "*****", " *** ", "  *  "]
        assert r2 == expect2, f"n=3 应为 5 行菱形，得到 {r2}"
        # 再测一个 n=2
        r2b = exercise_2_diamond(2)
        expect2b = [" * ", "***", " * "]
        assert r2b == expect2b, f"n=2 应为 {expect2b}，得到 {r2b}"
        print("  ✅ 通过（n=3 和 n=2 都正确）")
    except AssertionError as e:
        print(f"  ❌ 未通过：{e}")
        print("  提示：上行 range(1,n+1)，下行 range(n-1,0,-1)，星数 2*i-1，center(2*n-1)")
        return

    print("\n== 练习 3：统计字符频率 ==")
    try:
        r3 = exercise_3_char_frequency("Hello, World!")
        print(f"  'Hello, World!' -> {r3}")
        expect3 = {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}
        assert r3 == expect3, f"应得 {expect3}，得到 {r3}"
        r3b = exercise_3_char_frequency("AaA")
        print(f"  'AaA' -> {r3b}")
        assert r3b == {'a': 3}, f"应得 {{'a': 3}}，得到 {r3b}"
        print("  ✅ 通过")
    except AssertionError as e:
        print(f"  ❌ 未通过：{e}")
        print("  提示：用字典推导式 {ch: lowered.count(ch) for ch in lowered if ch.isalnum()}")
        return

    print("\n== 练习 4：简易菜单 match-case ==")
    try:
        cases4 = [("1", "开始游戏"), ("2", "加载存档"), ("3", "设置"),
                  ("4", "退出"), ("0", "无效选项"), ("9", "无效选项")]
        for choice, expect in cases4:
            got = exercise_4_menu(choice)
            print(f"  '{choice}' -> {got!r}")
            assert got == expect, f"choice={choice!r} 应得 {expect!r}，得到 {got!r}"
        print("  ✅ 通过")
    except AssertionError as e:
        print(f"  ❌ 未通过：{e}")
        print("  提示：用 match choice: case '1': ... case _: ...（必须用 match-case）")
        return

    print("\n== 练习 5：求小于 n 的质数 ==")
    try:
        r5a = exercise_5_primes(2)
        r5b = exercise_5_primes(10)
        r5c = exercise_5_primes(20)
        print(f"  primes(<2)  -> {r5a}")
        print(f"  primes(<10) -> {r5b}")
        print(f"  primes(<20) -> {r5c}")
        assert r5a == [], f"<2 应为 []，得到 {r5a}"
        assert r5b == [2, 3, 5, 7], f"<10 应为 [2,3,5,7]，得到 {r5b}"
        assert r5c == [2, 3, 5, 7, 11, 13, 17, 19], f"<20 得到 {r5c}"
        print("  ✅ 通过")
    except AssertionError as e:
        print(f"  ❌ 未通过：{e}")
        print("  提示：嵌套循环，内层 for-else，else 里 append（没 break 即质数）")
        return

    print("\n🎉 全部练习完成！")


if __name__ == "__main__":
    main()
