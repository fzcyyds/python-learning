"""课程 06 · 面向对象编程 练习

完成下面的 TODO，然后用 uv run 验证：
    uv run exercises.py

每个函数都有 assert 自动验证，未完成会给出友好提示。
"""
from __future__ import annotations

import sys
from dataclasses import dataclass, field

# Windows 控制台默认 GBK，强制 UTF-8 避免中文/emoji 报错
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# =====================================================================
# 练习 1：图书馆藏书系统
# =====================================================================
class Book:
    """图书：演示封装、特殊方法。

    - 用 _title / _author 存储并通过 @property 暴露（只读）
    - __str__ 返回可读字符串
    - __eq__ 按 (title, author) 判等，便于去重
    """

    def __init__(self, title: str, author: str) -> None:
        self._title = title
        self._author = author
        self.borrowed = False

    # TODO 1.1：用 @property 暴露只读的 title
    @property
    def title(self) -> str:
        # ===== 在下方写代码 =====

        # ===== 结束 =====
        return ""  # 改成正确返回

    # TODO 1.2：用 @property 暴露只读的 author
    @property
    def author(self) -> str:
        # ===== 在下方写代码 =====

        # ===== 结束 =====
        return ""  # 改成正确返回

    # TODO 1.3：实现 __str__，返回 "《title》- author"
    def __str__(self) -> str:
        # ===== 在下方写代码 =====

        # ===== 结束 =====
        return ""

    # TODO 1.4：实现 __eq__，按 (title, author) 判等
    def __eq__(self, other: object) -> bool:
        # ===== 在下方写代码 =====

        # ===== 结束 =====
        return False

    # TODO 1.5：实现 __repr__，形如 Book(title=..., author=...)
    def __repr__(self) -> str:
        # ===== 在下方写代码 =====

        # ===== 结束 =====
        return ""


class Library:
    """图书馆：演示组合（Library 拥有多个 Book）、容器特殊方法。

    要求实现：
    - add_book(book)：添加，重复（按 title+author 判等）则忽略
    - find_by_author(author)：返回该作者所有书
    - __len__：返回藏书总数
    - __contains__：支持 `book in library`
    - __iter__：支持 for book in library
    """

    def __init__(self) -> None:
        self._books: list[Book] = []

    def add_book(self, book: Book) -> None:
        """TODO 1.6：添加图书，重复则忽略。"""
        # ===== 在下方写代码 =====

        # ===== 结束 =====

    def find_by_author(self, author: str) -> list[Book]:
        """TODO 1.7：按作者查找。"""
        # ===== 在下方写代码 =====

        # ===== 结束 =====
        return []

    # TODO 1.8：实现 __len__ 返回藏书数量
    def __len__(self) -> int:
        # ===== 在下方写代码 =====

        # ===== 结束 =====
        return 0

    # TODO 1.9：实现 __contains__ 支持 `book in lib`
    def __contains__(self, book: object) -> bool:
        # ===== 在下方写代码 =====

        # ===== 结束 =====
        return False

    # TODO 1.10：实现 __iter__ 让 Library 可迭代
    def __iter__(self):
        # ===== 在下方写代码 =====

        # ===== 结束 =====
        return iter([])  # 改成正确实现


# =====================================================================
# 练习 2：自定义队列类 MyQueue
# =====================================================================
class MyQueue:
    """先进先出队列：演示 __len__ / __iter__ / __repr__。

    要求：
    - enqueue(item) 入队
    - dequeue() 出队，空队列抛 IndexError
    - peek() 查看队首但不移除
    - __len__ / __iter__ / __repr__ 全部实现
    - __bool__：空队列为 False，非空为 True
    """

    def __init__(self) -> None:
        self._items: list[object] = []

    def enqueue(self, item: object) -> None:
        """TODO 2.1：入队（加到队尾）。"""
        # ===== 在下方写代码 =====

        # ===== 结束 =====

    def dequeue(self) -> object:
        """TODO 2.2：出队（移除队首）。空队列抛 IndexError("队列为空")。"""
        # ===== 在下方写代码 =====

        # ===== 结束 =====
        return None

    def peek(self) -> object:
        """TODO 2.3：查看队首不移除。空队列抛 IndexError。"""
        # ===== 在下方写代码 =====

        # ===== 结束 =====
        return None

    def __len__(self) -> int:
        """TODO 2.4"""
        # ===== 在下方写代码 =====

        # ===== 结束 =====
        return 0

    def __bool__(self) -> bool:
        """TODO 2.5：非空为 True。"""
        # ===== 在下方写代码 =====

        # ===== 结束 =====
        return False

    def __iter__(self):
        """TODO 2.6：按出队顺序迭代。"""
        # ===== 在下方写代码 =====

        # ===== 结束 =====
        return iter([])

    def __repr__(self) -> str:
        return f"MyQueue({self._items!r})"


# =====================================================================
# 练习 3：让对象可索引 —— 实现 __getitem__
# =====================================================================
class Matrix:
    """二维矩阵：用嵌套 list 存储，实现 __getitem__ 支持双下标 m[i][j]。

    进一步（可选挑战）：实现 __setitem__，使 m[i][j] = v 能工作。
    """

    def __init__(self, rows: int, cols: int, fill: float = 0.0) -> None:
        self.rows = rows
        self.cols = cols
        self._data: list[list[float]] = [
            [fill for _ in range(cols)] for _ in range(rows)
        ]

    def __getitem__(self, i: int) -> list[float]:
        """TODO 3.1：返回第 i 行，使 m[i][j] 能取到元素。"""
        # ===== 在下方写代码 =====

        # ===== 结束 =====
        return []

    def __setitem__(self, i: int, row: list[float]) -> None:
        """TODO 3.2（可选）：整行赋值。"""
        # ===== 在下方写代码 =====

        # ===== 结束 =====

    def __len__(self) -> int:
        return self.rows

    def __repr__(self) -> str:
        return f"Matrix({self._data!r})"


# =====================================================================
# 练习 4：dataclass 学生排序
# =====================================================================
@dataclass
class Student:
    """学生：用 dataclass 表示，要求按 (grade 降序, name 升序) 排序。

    实现 __lt__ 让 sorted(students) 能直接按上述规则排序。
    提示：dataclass 默认不会生成 __lt__，需要自己写或加 order=True。
    """
    name: str
    grade: float

    # TODO 4.1：实现 __lt__
    # 规则：grade 高的排在前面；grade 相同时 name 字典序小的在前
    def __lt__(self, other: "Student") -> bool:
        # ===== 在下方写代码 =====

        # ===== 结束 =====
        return False


# =====================================================================
# 验证
# =====================================================================
def check_exercise_1() -> bool:
    """检查练习 1。"""
    b1 = Book("Python 之路", "Guido")
    b2 = Book("Python 之路", "Guido")
    b3 = Book("流畅的 Python", "Luciano")
    if b1.title != "Python 之路" or b1.author != "Guido":
        return False
    if str(b1) != "《Python 之路》- Guido":
        return False
    if not (b1 == b2) or b1 == b3:
        return False
    if repr(b1) != "Book(title='Python 之路', author='Guido')":
        return False

    lib = Library()
    lib.add_book(b1)
    lib.add_book(b2)  # 重复，应忽略
    lib.add_book(b3)
    if len(lib) != 2:
        return False
    if b1 not in lib:
        return False
    found = lib.find_by_author("Luciano")
    if len(found) != 1 or found[0].title != "流畅的 Python":
        return False
    titles = [b.title for b in lib]
    if set(titles) != {"Python 之路", "流畅的 Python"}:
        return False
    return True


def check_exercise_2() -> bool:
    """检查练习 2。"""
    q = MyQueue()
    if q:  # 空队列应为 False
        return False
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    if len(q) != 3:
        return False
    if not q:  # 非空应为 True
        return False
    if q.peek() != 1:
        return False
    if q.dequeue() != 1 or q.dequeue() != 2:
        return False
    # 迭代按出队顺序
    if list(q) != [3]:
        return False
    # 空队列抛 IndexError
    q.dequeue()
    try:
        q.dequeue()
        return False
    except IndexError:
        pass
    return True


def check_exercise_3() -> bool:
    """检查练习 3。"""
    m = Matrix(2, 3, fill=0.0)
    m[0][0] = 1.0  # __setitem__ 返回行后给 list 赋值也能工作
    if m[0][0] != 1.0:
        return False
    if m[1][2] != 0.0:
        return False
    if len(m) != 2:
        return False
    return True


def check_exercise_4() -> bool:
    """检查练习 4。"""
    students = [
        Student("Alice", 90),
        Student("Bob", 85),
        Student("Carol", 90),
        Student("Dave", 95),
    ]
    ordered = sorted(students)
    expected_names = ["Dave", "Alice", "Carol", "Bob"]
    return [s.name for s in ordered] == expected_names


def main() -> None:
    results = [
        ("练习 1：图书馆藏书系统", check_exercise_1),
        ("练习 2：自定义队列 MyQueue", check_exercise_2),
        ("练习 3：可索引 Matrix", check_exercise_3),
        ("练习 4：dataclass 学生排序", check_exercise_4),
    ]
    all_ok = True
    for name, fn in results:
        try:
            ok = fn()
        except Exception as e:
            ok = False
            print(f"  ⚠️ {name} 运行出错：{type(e).__name__}: {e}")
        status = "✅ 通过" if ok else "❌ 未完成"
        print(f"{name}：{status}")
        if not ok:
            all_ok = False
    if all_ok:
        print("\n🎉 全部练习完成！")
    else:
        print("\n💡 提示：打开 exercises.py，按 TODO 注释逐个完成。")
        sys.exit(1)


if __name__ == "__main__":
    main()
