"""课程 04 · 数据结构 练习

完成下面的 TODO，然后用 uv run 验证：
    uv run exercises.py

每个函数都有 assert 自动校验答案，未完成时会给出友好提示。
建议先自己写，写完再运行检查。
"""
from __future__ import annotations

import sys
from collections import Counter, defaultdict, deque

# Windows 控制台默认 GBK，强制 UTF-8 避免中文/emoji 报错
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# ============================================================
# 练习 1：学生成绩单管理（list + dict 嵌套）
# ============================================================
def exercise_1_student_manager() -> dict:
    """TODO 1：根据给定的学生列表完成统计。

    输入：
        students = [
            {"name": "Alice", "score": 90},
            {"name": "Bob", "score": 85},
            {"name": "Carol", "score": 95},
            {"name": "Dave", "score": 70},
            {"name": "Eve", "score": 95},
        ]
    要求返回一个字典，包含：
        - "average": 平均分（float，保留 2 位小数用 round(x, 2)）
        - "top":     最高分学生姓名列表（可能有并列，按原顺序）
        - "passed":  分数 >= 85 的学生姓名列表（按原顺序）
    """
    students = [
        {"name": "Alice", "score": 90},
        {"name": "Bob", "score": 85},
        {"name": "Carol", "score": 95},
        {"name": "Dave", "score": 70},
        {"name": "Eve", "score": 95},
    ]
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return {"average": 0.0, "top": [], "passed": []}


# ============================================================
# 练习 2：词频统计（Counter）
# ============================================================
def exercise_2_word_freq(text: str) -> list[tuple[str, int]]:
    """TODO 2：统计 text 中每个词的出现次数，返回按频次降序排序的列表。

    要求：
        - 用 split() 分词
        - 用 collections.Counter 统计
        - 用 most_common() 返回 [(word, count), ...]
    示例：
        exercise_2_word_freq("a b a c a b") == [("a", 3), ("b", 2), ("c", 1)]
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return []


# ============================================================
# 练习 3：购物车（dict + defaultdict）
# ============================================================
def exercise_3_shopping_cart(orders: list[tuple[str, int, float]]) -> dict:
    """TODO 3：把订单按商品名分组并计算总价。

    输入：orders = [(商品名, 数量, 单价), ...]
    要求返回字典：{商品名: 总价(数量*单价)}，按商品名升序排列的普通 dict。
    提示：可以用 defaultdict(float) 累加。
    示例：
        exercise_3_shopping_cart([("apple", 2, 3.0), ("apple", 1, 3.0), ("banana", 3, 2.0)])
        == {"apple": 9.0, "banana": 6.0}
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return {}


# ============================================================
# 练习 4：实现栈和队列（list 与 deque）
# ============================================================
def exercise_4_stack_and_queue(ops: list[tuple[str, int]]) -> tuple[list, list]:
    """TODO 4：模拟对一组操作的栈和队列行为。

    ops 中每个元素形如 ("push", x) 表示入栈/入队一个整数 x，
    ("pop", 0) 表示从栈/队列弹出一个元素。
    要求：
        - 栈用 list 实现（append 入栈、pop 出栈，后进先出 LIFO）
        - 队列用 collections.deque 实现（append 入队、popleft 出队，先进先出 FIFO）
        - 返回 (stack_out, queue_out)，分别为所有 pop 出来的元素列表（按弹出顺序）
    示例：
        ops = [("push", 1), ("push", 2), ("push", 3),
               ("pop", 0), ("pop", 0)]
        栈弹出顺序: 3, 2  -> stack_out == [3, 2]
        队列弹出顺序: 1, 2 -> queue_out == [1, 2]
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return [], []


# ============================================================
# 练习 5：列表去重并保持顺序（set 辅助）
# ============================================================
def exercise_5_dedupe_keep_order(items: list) -> list:
    """TODO 5：去掉重复元素，但保持首次出现的顺序。

    要求：用 set 记录已见过的元素，遍历一次完成。
    示例：
        exercise_5_dedupe_keep_order([3, 1, 3, 2, 1, 4]) == [3, 1, 2, 4]
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return []


# ============================================================
# 练习 6：字典合并（| 运算符 + 推导式）
# ============================================================
def exercise_6_merge_dicts(d1: dict, d2: dict) -> dict:
    """TODO 6：合并两个字典，相同 key 的值相加（仅针对数字）。

    要求：用字典推导式 + | 运算符或 set 运算实现。
    示例：
        exercise_6_merge_dicts({"a": 1, "b": 2}, {"b": 3, "c": 4})
        == {"a": 1, "b": 5, "c": 4}
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return {}


# ============================================================
# 主流程：自动校验所有练习
# ============================================================
def main() -> None:
    print("== 练习 1：学生成绩单管理 ==")
    r1 = exercise_1_student_manager()
    print(f"  结果: {r1}")
    assert round(r1["average"], 2) == 87.0, f"平均分应为 87.0，得到 {r1['average']}"
    assert r1["top"] == ["Carol", "Eve"], f"最高分学生应为 ['Carol', 'Eve']，得到 {r1['top']}"
    assert r1["passed"] == ["Alice", "Bob", "Carol", "Eve"], f"passed 错误: {r1['passed']}"
    print("  ✅ 通过\n")

    print("== 练习 2：词频统计 ==")
    r2 = exercise_2_word_freq("a b a c a b")
    print(f"  结果: {r2}")
    assert r2 == [("a", 3), ("b", 2), ("c", 1)], f"词频错误: {r2}"
    print("  ✅ 通过\n")

    print("== 练习 3：购物车 ==")
    r3 = exercise_3_shopping_cart([("apple", 2, 3.0), ("apple", 1, 3.0), ("banana", 3, 2.0)])
    print(f"  结果: {r3}")
    assert r3 == {"apple": 9.0, "banana": 6.0}, f"购物车错误: {r3}"
    print("  ✅ 通过\n")

    print("== 练习 4：栈和队列 ==")
    ops = [("push", 1), ("push", 2), ("push", 3), ("pop", 0), ("pop", 0)]
    r4_stack, r4_queue = exercise_4_stack_and_queue(ops)
    print(f"  栈弹出: {r4_stack}, 队列弹出: {r4_queue}")
    assert r4_stack == [3, 2], f"栈弹出顺序应为 [3, 2]，得到 {r4_stack}"
    assert r4_queue == [1, 2], f"队列弹出顺序应为 [1, 2]，得到 {r4_queue}"
    print("  ✅ 通过\n")

    print("== 练习 5：去重保持顺序 ==")
    r5 = exercise_5_dedupe_keep_order([3, 1, 3, 2, 1, 4])
    print(f"  结果: {r5}")
    assert r5 == [3, 1, 2, 4], f"去重错误: {r5}"
    print("  ✅ 通过\n")

    print("== 练习 6：字典合并 ==")
    r6 = exercise_6_merge_dicts({"a": 1, "b": 2}, {"b": 3, "c": 4})
    print(f"  结果: {r6}")
    assert r6 == {"a": 1, "b": 5, "c": 4}, f"合并错误: {r6}"
    print("  ✅ 通过\n")

    print("🎉 全部练习完成！")


if __name__ == "__main__":
    main()
