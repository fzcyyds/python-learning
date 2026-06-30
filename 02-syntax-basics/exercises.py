"""课程 02 · 基础语法 练习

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
# 练习 1：摄氏度转华氏度
# ============================================================
def exercise_1_celsius_to_fahrenheit(celsius: float) -> float:
    """TODO 1：把摄氏度转为华氏度。

    公式：F = C * 9 / 5 + 32
    要求：返回 float，结果保留 1 位小数（用 round）。

    示例：
        exercise_1_celsius_to_fahrenheit(0)   -> 32.0
        exercise_1_celsius_to_fahrenheit(100) -> 212.0
        exercise_1_celsius_to_fahrenheit(37)  -> 98.6
    """
    # ===== 在下方写代码 =====
    fahrenheit = celsius * 9 / 5 + 32
    return round(fahrenheit, 1)
    # ===== 结束 =====
    return 0.0


# ============================================================
# 练习 2：字符串反转
# ============================================================
def exercise_2_reverse_string(text: str) -> str:
    """TODO 2：返回字符串反转后的结果（不用 reversed/循环，用切片）。

    示例：
        exercise_2_reverse_string("Python") -> "nohtyP"
        exercise_2_reverse_string("abc")    -> "cba"
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return ""


# ============================================================
# 练习 3：简单计算器
# ============================================================
def exercise_3_calculator(a: float, op: str, b: float) -> float | str:
    """TODO 3：实现一个简单计算器，支持 + - * / 四种运算。

    要求：
        - op 为 "+" / "-" / "*" / "/" 之一
        - 除法时若 b == 0，返回字符串 "错误：除数不能为 0"
        - 除法结果用浮点（即便整除也返回 float，如 6/3 -> 2.0）
        - 其它未知 op 返回字符串 "错误：不支持的运算符"

    示例：
        exercise_3_calculator(6, "+", 4) -> 10.0
        exercise_3_calculator(6, "/", 3) -> 2.0
        exercise_3_calculator(6, "/", 0) -> "错误：除数不能为 0"
        exercise_3_calculator(6, "%", 4) -> "错误：不支持的运算符"
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return 0.0


# ============================================================
# 练习 4：格式化输出表格行
# ============================================================
def exercise_4_format_row(name: str, price: float, qty: int) -> str:
    """TODO 4：用 f-string 生成一行对齐的表格数据。

    要求（严格遵守，否则 assert 不过）：
        - name 左对齐，宽度 8
        - price 右对齐，宽度 8，保留 2 位小数
        - qty   右对齐，宽度 4
        - 三列之间用 " | " 分隔（注意两边都有空格）

    示例：
        exercise_4_format_row("苹果", 3.5, 2)
            -> "苹果      |     3.50 |    2"
        exercise_4_format_row("矿泉水", 12.0, 10)
            -> "矿泉水    |    12.00 |   10"

    提示：
        name 用 f"{name:<8}"
        price 用 f"{price:>8.2f}"
        qty   用 f"{qty:>4}"
        再用 " | ".join([左, 中, 右]) 拼接，或直接写在同一个 f-string 里
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return ""


# ============================================================
# 练习 5：统计数字各位之和
# ============================================================
def exercise_5_digit_sum(n: int) -> int:
    """TODO 5：计算一个非负整数各位数字之和。

    要求：
        - 不要把数字转成字符串处理（练习算术运算）
        - 用 % 10 取个位，用 // 10 去掉个位，循环累加
        - n == 0 时返回 0

    示例：
        exercise_5_digit_sum(0)    -> 0
        exercise_5_digit_sum(123)  -> 6      # 1+2+3
        exercise_5_digit_sum(9999) -> 36
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return 0


def main() -> None:
    print("== 练习 1：摄氏度转华氏度 ==")
    try:
        r1a = exercise_1_celsius_to_fahrenheit(0)
        r1b = exercise_1_celsius_to_fahrenheit(100)
        r1c = exercise_1_celsius_to_fahrenheit(37)
        print(f"  0°C   -> {r1a}")
        print(f"  100°C -> {r1b}")
        print(f"  37°C  -> {r1c}")
        assert r1a == 32.0, f"0°C 应为 32.0，得到 {r1a}"
        assert r1b == 212.0, f"100°C 应为 212.0，得到 {r1b}"
        assert r1c == 98.6, f"37°C 应为 98.6，得到 {r1c}"
        print("  ✅ 通过")
    except AssertionError as e:
        print(f"  ❌ 未通过：{e}")
        print("  提示：公式 F = C * 9 / 5 + 32，再用 round(x, 1)")
        return

    print("\n== 练习 2：字符串反转 ==")
    try:
        r2a = exercise_2_reverse_string("Python")
        r2b = exercise_2_reverse_string("abc")
        print(f"  Python -> {r2a!r}")
        print(f"  abc    -> {r2b!r}")
        assert r2a == "nohtyP", f"应得 'nohtyP'，得到 {r2a!r}"
        assert r2b == "cba", f"应得 'cba'，得到 {r2b!r}"
        print("  ✅ 通过")
    except AssertionError as e:
        print(f"  ❌ 未通过：{e}")
        print("  提示：用切片 [::-1] 一步反转")
        return

    print("\n== 练习 3：简单计算器 ==")
    try:
        cases = [
            ((6, "+", 4), 10.0),
            ((6, "-", 4), 2.0),
            ((6, "*", 4), 24.0),
            ((6, "/", 3), 2.0),
            ((6, "/", 0), "错误：除数不能为 0"),
            ((6, "%", 4), "错误：不支持的运算符"),
        ]
        for (a, op, b), expect in cases:
            got = exercise_3_calculator(a, op, b)
            print(f"  {a} {op} {b} -> {got!r}")
            assert got == expect, f"应得 {expect!r}，得到 {got!r}"
        print("  ✅ 通过")
    except AssertionError as e:
        print(f"  ❌ 未通过：{e}")
        print("  提示：用 if/elif 分支处理 + - * /，注意除零和未知运算符")
        return

    print("\n== 练习 4：格式化输出表格行 ==")
    try:
        r4a = exercise_4_format_row("苹果", 3.5, 2)
        r4b = exercise_4_format_row("矿泉水", 12.0, 10)
        # 用标准 f-string 格式说明符生成期望值，避免手工数空格出错
        expect4a = f"{'苹果':<8} | {3.5:>8.2f} | {2:>4}"
        expect4b = f"{'矿泉水':<8} | {12.0:>8.2f} | {10:>4}"
        print(f"  {r4a!r}")
        print(f"  {r4b!r}")
        assert r4a == expect4a, f"应得 {expect4a!r}，得到 {r4a!r}"
        assert r4b == expect4b, f"应得 {expect4b!r}，得到 {r4b!r}"
        print("  ✅ 通过")
    except AssertionError as e:
        print(f"  ❌ 未通过：{e}")
        print("  提示：name:<8  price:>8.2f  qty:>4，用 ' | ' 分隔")
        return

    print("\n== 练习 5：各位数字之和 ==")
    try:
        r5a = exercise_5_digit_sum(0)
        r5b = exercise_5_digit_sum(123)
        r5c = exercise_5_digit_sum(9999)
        print(f"  0    -> {r5a}")
        print(f"  123  -> {r5b}")
        print(f"  9999 -> {r5c}")
        assert r5a == 0, f"0 应为 0，得到 {r5a}"
        assert r5b == 6, f"123 应为 6，得到 {r5b}"
        assert r5c == 36, f"9999 应为 36，得到 {r5c}"
        print("  ✅ 通过")
    except AssertionError as e:
        print(f"  ❌ 未通过：{e}")
        print("  提示：while n: total += n % 10; n //= 10")
        return

    print("\n🎉 全部练习完成！")


if __name__ == "__main__":
    main()
