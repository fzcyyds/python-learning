"""课程 05 · 函数与模块 练习

完成下面的 TODO，然后用 uv run 验证：
    uv run exercises.py

每个函数都有 assert 自动校验答案，未完成时会给出友好提示。
提示：本文件本身就是一个模块（exercises），可被其他代码 import。
"""
from __future__ import annotations

import sys

# Windows 控制台默认 GBK，强制 UTF-8 避免中文/emoji 报错
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# ============================================================
# 练习 1：可变参数求和（*args + **kwargs）
# ============================================================
def exercise_1_var_sum(*args: float, factor: float = 1.0) -> float:
    """TODO 1：实现可变参数求和，并支持 factor 倍数。

    要求：
        - 用 *args 接收任意多个数字
        - 用仅关键字参数 factor（默认 1.0）作为乘数
        - 返回 (所有 args 之和) * factor
    示例：
        exercise_1_var_sum(1, 2, 3)            == 6.0
        exercise_1_var_sum(1, 2, 3, factor=2)  == 12.0
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return 0.0


# ============================================================
# 练习 2：用 lambda 排序
# ============================================================
def exercise_2_lambda_sort(students: list[dict]) -> list[dict]:
    """TODO 2：用 sorted + lambda 按分数降序、姓名升序排序。

    要求：返回新列表（不修改原列表），sorted(key=lambda ...)
    排序规则：先按 score 降序，score 相同再按 name 升序。
    示例：
        students = [{"name": "Alice", "score": 90},
                    {"name": "Bob", "score": 95},
                    {"name": "Carol", "score": 90}]
        结果 -> Bob(95), Alice(90), Carol(90)
    提示：lambda 返回元组，元组按元素依次比较；降序可用 -score。
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return []


# ============================================================
# 练习 3：闭包做累加器
# ============================================================
def exercise_3_accumulator(initial: float = 0.0):
    """TODO 3：返回一个闭包，每次调用把传入的值累加并返回当前总和。

    要求：
        - 外层函数接收 initial 作为初始值
        - 内层函数接收一个数，累加到外层变量并返回累加结果
        - 用 nonlocal 修改外层变量
    示例：
        acc = exercise_3_accumulator(10)
        acc(5)   -> 15.0
        acc(3)   -> 18.0
        acc(2)   -> 20.0
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return lambda x: 0.0


# ============================================================
# 练习 4：高阶函数 map / filter / reduce
# ============================================================
def exercise_4_higher_order(nums: list[int]) -> dict:
    """TODO 4：用 map/filter/reduce 完成三步运算。

    步骤：
        1. 用 filter 保留 nums 中的偶数
        2. 用 map 把偶数平方
        3. 用 reduce 求平方后的累加和（初始值 0）
    返回: {"evens": [偶数列表], "squares": [平方列表], "total": 累加和}
    提示：reduce 需从 functools 导入。
    示例：
        exercise_4_higher_order([1, 2, 3, 4, 5, 6])
        == {"evens": [2, 4, 6], "squares": [4, 16, 36], "total": 56}
    """
    from functools import reduce  # 在函数内导入也可以
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return {"evens": [], "squares": [], "total": 0}


# ============================================================
# 练习 5：模块导入实践（math + statistics）
# ============================================================
def exercise_5_module_usage(data: list[float]) -> dict:
    """TODO 5：导入 math 和 statistics 模块，计算数据统计量。

    要求：
        - import math, statistics
        - 返回字典包含：
            "mean":   平均值（statistics.mean）
            "stdev":  样本标准差（statistics.stdev，数据长度 >= 2）
            "sqrt_max": 最大值的平方根（math.sqrt(max(data))）
            "ceil_mean": 平均值向上取整（math.ceil(mean)）
    示例：
        exercise_5_module_usage([1, 2, 3, 4, 5])
        == {"mean": 3.0, "stdev": statistics.stdev([1,2,3,4,5]),
            "sqrt_max": 2.23606797749979, "ceil_mean": 3}
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return {"mean": 0.0, "stdev": 0.0, "sqrt_max": 0.0, "ceil_mean": 0}


# ============================================================
# 练习 6：带类型注解与文档字符串的函数
# ============================================================
def exercise_6_typed_greet(name: str, times: int = 1) -> str:
    """TODO 6：写一个带类型注解和文档字符串的函数。

    要求：
        - 参数 name（str）、times（int，默认 1）
        - 返回 str，内容是把 "Hi, {name}! " 重复 times 次（末尾去空格）
        - 补全下方文档字符串（已有骨架，保持即可）
    示例：
        exercise_6_typed_greet("Py")      == "Hi, Py!"
        exercise_6_typed_greet("Py", 2)   == "Hi, Py! Hi, Py!"
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return ""


# ============================================================
# 主流程：自动校验所有练习
# ============================================================
def main() -> None:
    print("== 练习 1：可变参数求和 ==")
    r1a = exercise_1_var_sum(1, 2, 3)
    r1b = exercise_1_var_sum(1, 2, 3, factor=2)
    print(f"  sum(1,2,3)={r1a}, sum(1,2,3,factor=2)={r1b}")
    assert r1a == 6.0, f"应为 6.0，得到 {r1a}"
    assert r1b == 12.0, f"应为 12.0，得到 {r1b}"
    print("  ✅ 通过\n")

    print("== 练习 2：用 lambda 排序 ==")
    students = [
        {"name": "Alice", "score": 90},
        {"name": "Bob", "score": 95},
        {"name": "Carol", "score": 90},
    ]
    r2 = exercise_2_lambda_sort(students)
    print(f"  结果: {r2}")
    names = [s["name"] for s in r2]
    assert names == ["Bob", "Alice", "Carol"], f"排序错误: {names}"
    print("  ✅ 通过\n")

    print("== 练习 3：闭包累加器 ==")
    acc = exercise_3_accumulator(10)
    a1, a2, a3 = acc(5), acc(3), acc(2)
    print(f"  acc(5)={a1}, acc(3)={a2}, acc(2)={a3}")
    assert (a1, a2, a3) == (15.0, 18.0, 20.0), f"累加错误: {(a1, a2, a3)}"
    print("  ✅ 通过\n")

    print("== 练习 4：高阶函数 ==")
    r4 = exercise_4_higher_order([1, 2, 3, 4, 5, 6])
    print(f"  结果: {r4}")
    assert r4["evens"] == [2, 4, 6], f"evens 错误: {r4['evens']}"
    assert r4["squares"] == [4, 16, 36], f"squares 错误: {r4['squares']}"
    assert r4["total"] == 56, f"total 错误: {r4['total']}"
    print("  ✅ 通过\n")

    print("== 练习 5：模块导入实践 ==")
    import math as _math
    import statistics as _st
    r5 = exercise_5_module_usage([1, 2, 3, 4, 5])
    print(f"  结果: {r5}")
    assert r5["mean"] == 3.0, f"mean 错误: {r5['mean']}"
    assert abs(r5["stdev"] - _st.stdev([1, 2, 3, 4, 5])) < 1e-9, f"stdev 错误"
    assert abs(r5["sqrt_max"] - _math.sqrt(5)) < 1e-9, f"sqrt_max 错误"
    assert r5["ceil_mean"] == 3, f"ceil_mean 错误: {r5['ceil_mean']}"
    print("  ✅ 通过\n")

    print("== 练习 6：类型注解与文档字符串 ==")
    r6a = exercise_6_typed_greet("Py")
    r6b = exercise_6_typed_greet("Py", 2)
    print(f"  greet('Py')={r6a!r}, greet('Py',2)={r6b!r}")
    assert r6a == "Hi, Py!", f"应为 'Hi, Py!'，得到 {r6a!r}"
    assert r6b == "Hi, Py! Hi, Py!", f"应为 'Hi, Py! Hi, Py!'，得到 {r6b!r}"
    # 检查类型注解存在
    hints = exercise_6_typed_greet.__annotations__
    assert "name" in hints and "return" in hints, f"缺少类型注解: {hints}"
    print("  ✅ 通过\n")

    print("🎉 全部练习完成！")


if __name__ == "__main__":
    main()
