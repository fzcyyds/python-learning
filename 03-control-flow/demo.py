"""课程 03 · 流程控制 示例代码

运行方式（确保在 03-control-flow 目录下）：
    uv run demo.py

本脚本演示 Python 流程控制的全部核心知识点，分组输出、便于对照学习：
    if/elif/else、三元表达式、for 循环、while 循环、
    break/continue/pass/else 子句、match-case 结构化模式匹配、
    推导式（列表/字典/集合/生成器）、嵌套循环与 range 三种形式。
"""
from __future__ import annotations

import sys

# Windows 控制台默认 GBK，遇到中文/emoji 会 UnicodeEncodeError
# 强制 stdout/stderr 用 UTF-8，是跨平台脚本的标准做法
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def section(title: str) -> None:
    """打印分节标题，让输出更直观。"""
    print(f"\n{'=' * 60}\n{title}\n{'-' * 60}")


# ============================================================
# 1. if / elif / else 分支
# ============================================================
def show_if() -> None:
    section("1. if / elif / else 分支")

    score = 76
    print(f"score = {score}")
    if score >= 90:
        grade = "优秀"
    elif score >= 80:
        grade = "良好"
    elif score >= 60:
        grade = "及格"
    else:
        grade = "不及格"
    print(f"  等级：{grade}")

    # if 可以单独使用（无 else）
    n = 10
    if n % 2 == 0:
        print(f"  {n} 是偶数")

    # 条件为假时啥也不做（没有 else）
    x = -3
    if x > 0:
        print(f"  {x} 是正数")  # 不会执行

    # 多条件用 elif 串联（只匹配第一个为真的分支）
    hour = 14
    if hour < 12:
        period = "上午"
    elif hour < 18:
        period = "下午"
    else:
        period = "晚上"
    print(f"  {hour} 点属于：{period}")


# ============================================================
# 2. 条件表达式（三元）
# ============================================================
def show_ternary() -> None:
    section("2. 条件表达式（三元 x if cond else y）")

    age = 17
    # 语法：结果1 if 条件 else 结果2
    status = "成年" if age >= 18 else "未成年"
    print(f"  age={age} -> {status}")

    # 三元可嵌套，但不推荐写太深（影响可读性）
    score = 75
    label = "优" if score >= 90 else "良" if score >= 80 else "中" if score >= 60 else "差"
    print(f"  score={score} -> {label}")

    # 常用于赋默认值
    name = ""
    display = name if name else "匿名"
    print(f"  name='' -> {display!r}")

    # 用于列表赋值/返回值
    n = 5
    print(f"  {n} 的绝对值：{n if n >= 0 else -n}")


# ============================================================
# 3. for 循环
# ============================================================
def show_for() -> None:
    section("3. for 循环（遍历各种可迭代对象）")

    # 3.1 遍历 range
    print("【3.1 遍历 range(5)】")
    for i in range(5):
        print(f"  i={i}", end=" ")
    print()

    # 3.2 遍历 list
    print("【3.2 遍历 list】")
    fruits = ["苹果", "香蕉", "橘子"]
    for fruit in fruits:
        print(f"  {fruit}", end=" ")
    print()

    # 3.3 遍历 str
    print("【3.3 遍历 str】")
    for ch in "Py":
        print(f"  {ch}", end=" ")
    print()

    # 3.4 遍历 dict（默认遍历 key）
    print("【3.4 遍历 dict】")
    scores = {"语文": 90, "数学": 85, "英语": 95}
    for k in scores:                      # 默认遍历 key
        print(f"  key={k}", end=" ")
    print()
    for k, v in scores.items():           # 同时取 key 和 value
        print(f"  {k}={v}", end=" ")
    print()

    # 3.5 enumerate：带索引遍历
    print("【3.5 enumerate 带索引】")
    for idx, fruit in enumerate(fruits):
        print(f"  [{idx}] {fruit}", end="  ")
    print()
    for idx, fruit in enumerate(fruits, start=1):  # 索引从 1 开始
        print(f"  {idx}. {fruit}", end="  ")
    print()

    # 3.6 zip：并行遍历多个序列
    print("【3.6 zip 并行遍历】")
    names = ["Alice", "Bob", "Carol"]
    ages = [18, 20, 22]
    for name, age in zip(names, ages):
        print(f"  {name}({age})", end="  ")
    print()
    # zip 以最短的序列为准；zip_longest 在 itertools 里


# ============================================================
# 4. while 循环
# ============================================================
def show_while() -> None:
    section("4. while 循环")

    # 基本计数循环
    print("【基本计数】")
    n = 0
    while n < 3:
        print(f"  n={n}", end=" ")
        n += 1
    print()

    # 累加求和
    print("【1+2+...+100】")
    total, i = 0, 1
    while i <= 100:
        total += i
        i += 1
    print(f"  结果 = {total}")

    # 模拟"猜数字"逻辑（不真正 input，直接演示循环）
    print("【猜数字逻辑演示】")
    target, guess, steps = 7, 0, 0
    guesses = [3, 9, 7]  # 模拟用户的猜测序列
    while guess != target:
        guess = guesses[steps]
        steps += 1
        if guess < target:
            print(f"  第 {steps} 次猜 {guess}：小了")
        elif guess > target:
            print(f"  第 {steps} 次猜 {guess}：大了")
        else:
            print(f"  第 {steps} 次猜 {guess}：猜中！共用 {steps} 次")
    print("  提示：真实场景用 while + input() 让用户反复输入")


# ============================================================
# 5. break / continue / pass / else
# ============================================================
def show_break_continue() -> None:
    section("5. break / continue / pass / else 子句")

    # break：立即跳出整个循环
    print("【break：找到第一个 3 的倍数就停】")
    for i in range(1, 20):
        if i % 3 == 0:
            print(f"  找到：{i}")
            break
        print(f"  跳过 {i}")

    # continue：跳过本次剩余代码，进入下一次循环
    print("\n【continue：只打印奇数】")
    for i in range(8):
        if i % 2 == 0:
            continue  # 偶数跳过，不执行下面的 print
        print(f"  {i}", end=" ")
    print()

    # pass：空语句，占位用（语法上需要一个语句但什么都不做）
    print("\n【pass：占位】")
    for i in range(3):
        if i == 1:
            pass  # 这里什么都不做（常用于先搭骨架）
        else:
            print(f"  处理 i={i}")

    # for-else：循环正常结束（没被 break）才执行 else
    print("\n【for-else：判断是否找到目标】")
    target = 5
    for i in [1, 2, 3]:
        if i == target:
            print(f"  找到 {target}，提前 break")
            break
    else:
        # 上面 break 了，这里不会执行
        print(f"  没找到 {target}（循环正常结束）")

    print("  --- 换一组数据 ---")
    for i in [1, 2, 3]:
        if i == target:
            print(f"  找到 {target}，提前 break")
            break
    else:
        print(f"  没找到 {target}（循环正常结束才会走到 else）")

    # while-else：同理，没被 break 就执行 else
    print("\n【while-else】")
    n = 0
    while n < 3:
        print(f"  n={n}")
        n += 1
    else:
        print("  while 正常结束（未被 break），执行 else")


# ============================================================
# 6. match-case 结构化模式匹配（Python 3.10+）
# ============================================================
def show_match() -> None:
    section("6. match-case 结构化模式匹配（Python 3.10+）")

    # 6.1 字面量匹配
    print("【6.1 字面量匹配】")

    def http_status(code: int) -> str:
        match code:
            case 200:
                return "OK"
            case 404:
                return "Not Found"
            case 500:
                return "Server Error"
            case _:  # _ 是通配符，匹配任意值（类似 default）
                return "Unknown"

    for code in [200, 404, 500, 403]:
        print(f"  {code} -> {http_status(code)}")

    # 6.2 解构（拆开序列/字典）
    print("\n【6.2 解构匹配】")

    def describe(point: object) -> str:
        match point:
            case (0, 0):
                return "原点"
            case (0, y):
                return f"y 轴上，y={y}"
            case (x, 0):
                return f"x 轴上，x={x}"
            case (x, y):
                return f"普通点 ({x}, {y})"
            case _:
                return "未知"

    for p in [(0, 0), (0, 5), (3, 0), (2, 4)]:
        print(f"  {p} -> {describe(p)}")

    # 解构列表（带星号）
    print("\n【6.3 解构列表（星号收尾）】")

    def head_tail(items: list) -> str:
        match items:
            case []:
                return "空列表"
            case [x]:
                return f"单元素：{x}"
            case [first, *rest]:
                return f"首元素={first}，其余={rest}"

    for lst in [[], [10], [1, 2, 3, 4]]:
        print(f"  {lst} -> {head_tail(lst)}")

    # 6.4 守卫（case ... if 条件）
    print("\n【6.4 守卫 if 条件】")

    def classify_num(n: int) -> str:
        match n:
            case x if x < 0:
                return "负数"
            case x if x == 0:
                return "零"
            case x if x < 10:
                return "小正数"
            case _:
                return "大正数"

    for n in [-3, 0, 7, 99]:
        print(f"  {n} -> {classify_num(n)}")

    # 6.5 字典解构
    print("\n【6.5 字典解构】")

    def handle_cmd(cmd: dict) -> str:
        match cmd:
            case {"action": "quit"}:
                return "退出"
            case {"action": "move", "direction": d}:
                return f"向 {d} 移动"
            case {"action": a}:
                return f"未知动作：{a}"
            case _:
                return "无法识别"

    for c in [{"action": "quit"}, {"action": "move", "direction": "北"}, {"action": "jump"}]:
        print(f"  {c} -> {handle_cmd(c)}")


# ============================================================
# 7. 推导式
# ============================================================
def show_comprehensions() -> None:
    section("7. 推导式（列表 / 字典 / 集合 / 生成器）")

    # 7.1 列表推导式 [表达式 for 变量 in 可迭代 if 条件]
    print("【7.1 列表推导式】")
    squares = [x * x for x in range(5)]
    print(f"  0~4 的平方：{squares}")

    evens = [x for x in range(10) if x % 2 == 0]
    print(f"  10 以内偶数：{evens}")

    # 带双重循环
    pairs = [(x, y) for x in range(2) for y in range(2)]
    print(f"  双重循环组合：{pairs}")

    # 7.2 字典推导式 {k表达式: v表达式 for ... if ...}
    print("\n【7.2 字典推导式】")
    square_map = {x: x * x for x in range(5)}
    print(f"  {{x: x²}}：{square_map}")

    # 翻转字典的 key/value
    original = {"a": 1, "b": 2}
    flipped = {v: k for k, v in original.items()}
    print(f"  翻转 {original} -> {flipped}")

    # 7.3 集合推导式 {表达式 for ... if ...}
    print("\n【7.3 集合推导式】")
    chars = {ch for ch in "hello world"}
    print(f"  'hello world' 的字符集合：{chars}")

    # 7.4 生成器表达式 (表达式 for ... if ...)
    print("\n【7.4 生成器表达式】")
    gen = (x * x for x in range(5))
    print(f"  生成器对象：{gen}")  # 本身不计算
    print(f"  转 list：{list(gen)}")  # 迭代时才计算

    # 生成器表达式常直接传给 sum/max/min
    total = sum(x * x for x in range(5))  # 不必先建列表，省内存
    print(f"  sum(x² for x in 0..4) = {total}")

    # 对比：列表推导式一次性生成全部，生成器惰性求值、省内存
    print("\n  小结：列表用 []，字典用 {}，集合用 {}，生成器用 ()")


# ============================================================
# 8. 嵌套循环与 break 配合 else（九九乘法表 + FizzBuzz）
# ============================================================
def show_nested() -> None:
    section("8. 嵌套循环：九九乘法表 & FizzBuzz")

    # 8.1 九九乘法表
    print("【8.1 九九乘法表】")
    for i in range(1, 10):
        for j in range(1, i + 1):
            print(f"{j}×{i}={i*j:<2}", end=" ")
        print()  # 每行结束换行

    # 8.2 FizzBuzz：3 的倍数 Fizz，5 的倍数 Buzz，3&5 的倍数 FizzBuzz
    print("\n【8.2 FizzBuzz（1~15）】")
    for n in range(1, 16):
        if n % 15 == 0:
            result = "FizzBuzz"
        elif n % 3 == 0:
            result = "Fizz"
        elif n % 5 == 0:
            result = "Buzz"
        else:
            result = str(n)
        print(f"  {result}", end=" ")
    print()

    # 8.3 嵌套循环 + break + else：判断质数
    print("\n【8.3 判断 1~10 中的质数（嵌套循环 + for-else）】")
    for num in range(2, 11):
        for div in range(2, num):
            if num % div == 0:
                break  # 找到因子，不是质数
        else:
            # 内层循环没被 break（没找到因子）-> 是质数
            print(f"  {num} 是质数", end=" ")
    print()


# ============================================================
# 9. range() 的三种参数形式
# ============================================================
def show_range() -> None:
    section("9. range() 的三种参数形式")

    # range(stop)：从 0 到 stop-1
    print(f"  range(5)        = {list(range(5))}")

    # range(start, stop)：从 start 到 stop-1
    print(f"  range(2, 6)      = {list(range(2, 6))}")

    # range(start, stop, step)：从 start 起，步长 step
    print(f"  range(1, 10, 2)  = {list(range(1, 10, 2))}   # 奇数")

    # 负步长：倒序
    print(f"  range(5, 0, -1)  = {list(range(5, 0, -1))}   # 倒序")

    # range 对象本身不占内存（惰性），常用于 for 循环
    print(f"  range(10)        = {range(10)}   # 是对象，不是列表")
    print("  小结：range 是惰性的，遍历或转 list 时才生成数字")


def main() -> None:
    print("课程 03 · Python 流程控制 演示")
    show_if()
    show_ternary()
    show_for()
    show_while()
    show_break_continue()
    show_match()
    show_comprehensions()
    show_nested()
    show_range()
    print("\n" + "=" * 60)
    print("✅ demo 运行完成。接下来请打开 exercises.py 完成练习。")


if __name__ == "__main__":
    main()
