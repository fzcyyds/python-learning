"""课程 06 · 面向对象编程（OOP）示例代码

运行方式（确保在 06-oop 目录下）：
    uv run demo.py

本脚本演示类与对象、封装、继承、多态、特殊方法、dataclass、组合等核心 OOP 概念，
全部用标准库实现，可直接运行。
"""
from __future__ import annotations

import sys
from abc import ABC, abstractmethod
from dataclasses import dataclass, field

# Windows 控制台默认 GBK，遇到 emoji/中文会 UnicodeEncodeError
# 强制 stdout/stderr 用 UTF-8，是跨平台脚本的标准做法
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# =====================================================================
# 一、类与对象 + 继承 + 多态：Animal / Dog / Cat
# =====================================================================
class Animal:
    """动物基类：演示类属性、实例属性、实例方法。"""

    species = "Animalia"  # 类属性：所有实例共享

    def __init__(self, name: str, age: int) -> None:
        self.name = name  # 实例属性：每个实例独有
        self.age = age

    def speak(self) -> str:
        """由子类重写以实现多态。"""
        return f"{self.name} 发出声音"

    def __repr__(self) -> str:
        return f"{type(self).__name__}(name={self.name!r}, age={self.age})"


class Dog(Animal):
    """狗：单继承演示，重写 speak 实现多态。"""

    def __init__(self, name: str, age: int, breed: str) -> None:
        super().__init__(name, age)  # 调用父类 __init__
        self.breed = breed

    def speak(self) -> str:
        return f"{self.name}（{self.breed}）说：汪汪！"

    def fetch(self) -> str:
        """Dog 独有的方法。"""
        return f"{self.name} 把球叼回来了"


class Cat(Animal):
    """猫：另一种子类。"""

    def __init__(self, name: str, age: int, indoor: bool = True) -> None:
        super().__init__(name, age)
        self.indoor = indoor

    def speak(self) -> str:
        return f"{self.name} 说：喵～"

    def purr(self) -> str:
        return f"{self.name} 呼噜呼噜～"


def demo_inheritance_polymorphism() -> None:
    print("== 一、继承与多态 ==")
    animals: list[Animal] = [
        Dog("旺财", 3, "中华田园犬"),
        Cat("咪咪", 2, indoor=True),
        Animal("神秘生物", 99),
    ]
    # 多态：同一调用 speak()，不同子类有不同行为
    for a in animals:
        print(f"  {a!r}")
        print(f"    speak -> {a.speak()}")
    # 类属性 vs 实例属性
    print(f"  Dog.species（类属性）  : {Dog.species}")
    print(f"  旺财.name （实例属性）: {animals[0].name}")
    # isinstance / issubclass
    print(f"  isinstance(Dog(), Animal) : {isinstance(animals[0], Animal)}")
    print(f"  issubclass(Cat, Animal)   : {issubclass(Cat, Animal)}")


# =====================================================================
# 二、封装 + @property：BankAccount
# =====================================================================
class BankAccount:
    """银行账户：演示 _balance 约定私有、@property 只读、setter 校验。"""

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner = owner
        self._balance = balance            # 约定私有
        self.__internal_id = "AC-001"      # 名称改写 -> _BankAccount__internal_id

    @property
    def balance(self) -> float:
        """只读属性：外部能读不能直接改。"""
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("存款金额必须为正")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        if amount > self._balance:
            raise ValueError(f"余额不足：当前 {self._balance}，要取 {amount}")
        self._balance -= amount

    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self._balance:.2f})"


def demo_encapsulation() -> None:
    print("\n== 二、封装与 @property ==")
    acc = BankAccount("小明", 100.0)
    print(f"  开户：{acc}")
    acc.deposit(50)
    print(f"  存 50 后：余额 = {acc.balance}")  # 通过 @property 读取
    acc.withdraw(30)
    print(f"  取 30 后：余额 = {acc.balance}")
    # 名称改写：直接 acc.__internal_id 会报错，但可访问改写后的名字
    print(f"  名称改写后属性名：_BankAccount__internal_id = {acc._BankAccount__internal_id}")
    # 演示 setter 校验（捕获异常，后面课程细讲 try/except）
    try:
        acc.withdraw(10000)
    except ValueError as e:
        print(f"  取款过多被拦截：{e}")


# =====================================================================
# 三、类方法 / 静态方法 / 工厂方法
# =====================================================================
class Counter:
    """计数器：演示 @classmethod 与 @staticmethod。"""

    total = 0  # 类属性：统计一共创建了多少实例

    def __init__(self, start: int = 0) -> None:
        self.count = start
        Counter.total += 1

    def increment(self) -> None:
        self.count += 1

    @classmethod
    def from_total(cls) -> "Counter":
        """类方法：常作为工厂方法，cls 指向类本身。"""
        return cls(start=cls.total)

    @staticmethod
    def help() -> str:
        """静态方法：无需 self/cls，相当于放在类命名空间里的工具函数。"""
        return "Counter 是一个简单的计数器"


def demo_methods() -> None:
    print("\n== 三、类方法与静态方法 ==")
    c1 = Counter(10)
    c2 = Counter(20)
    print(f"  创建了 {Counter.total} 个 Counter 实例")
    print(f"  Counter.help() : {Counter.help()}")
    c3 = Counter.from_total()  # 工厂方法
    print(f"  from_total() 创建：c3.count = {c3.count}")


# =====================================================================
# 四、抽象基类 abc
# =====================================================================
class Shape(ABC):
    """抽象基类：子类必须实现 area 和 perimeter，否则无法实例化。"""

    @abstractmethod
    def area(self) -> float: ...

    @abstractmethod
    def perimeter(self) -> float: ...

    def describe(self) -> str:
        """普通方法，子类可直接复用。"""
        return f"{type(self).__name__}: 面积={self.area():.2f}, 周长={self.perimeter():.2f}"


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        self.radius = radius

    def area(self) -> float:
        return 3.1415926 * self.radius ** 2

    def perimeter(self) -> float:
        return 2 * 3.1415926 * self.radius


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)


def demo_abc() -> None:
    print("\n== 四、抽象基类 abc ==")
    shapes: list[Shape] = [Circle(3), Rectangle(4, 5)]
    for s in shapes:
        print(f"  {s.describe()}")
    # 直接实例化抽象类会报 TypeError
    try:
        Shape()  # type: ignore[abstract]
    except TypeError as e:
        print(f"  Shape() 实例化失败（预期）：{e}")


# =====================================================================
# 五、特殊方法（魔术方法）：Vector
# =====================================================================
class Vector:
    """二维向量：演示 __add__/__eq__/__repr__/__hash__/__len__/__getitem__。"""

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __add__(self, other: "Vector") -> "Vector":
        """支持 v1 + v2。"""
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Vector") -> "Vector":
        return Vector(self.x - other.x, self.y - other.y)

    def __eq__(self, other: object) -> bool:
        """支持 v1 == v2。"""
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __lt__(self, other: "Vector") -> bool:
        """按模长比较大小，配合 __eq__ 让 sorted/<= 可用。"""
        return self._magnitude() < other._magnitude()

    def _magnitude(self) -> float:
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __hash__(self) -> int:
        """可哈希才能当 dict 键/放 set。"""
        return hash((self.x, self.y))

    def __len__(self) -> int:
        """len(v) 返回维度数。"""
        return 2

    def __getitem__(self, index: int) -> float:
        """支持 v[0] / v[1] 索引访问。"""
        return (self.x, self.y)[index]

    def __iter__(self):
        """支持 for x in v 迭代。"""
        yield self.x
        yield self.y

    def __repr__(self) -> str:
        return f"Vector({self.x}, {self.y})"

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"


def demo_special_methods() -> None:
    print("\n== 五、特殊方法（魔术方法）==")
    v1 = Vector(1, 2)
    v2 = Vector(3, 4)
    print(f"  v1 = {v1!r}, v2 = {v2!r}")
    print(f"  v1 + v2 = {v1 + v2}")
    print(f"  v2 - v1 = {v2 - v1}")
    print(f"  v1 == Vector(1,2) : {v1 == Vector(1, 2)}")
    print(f"  v1 < v2           : {v1 < v2}")
    print(f"  len(v1)           : {len(v1)}")
    print(f"  v1[0], v1[1]      : {v1[0]}, {v1[1]}")
    print(f"  list(v1)          : {list(v1)}")
    print(f"  hash(v1)          : {hash(v1)}")
    # 因为定义了 __lt__ 和 __eq__，可以排序
    vecs = [Vector(3, 4), Vector(1, 1), Vector(0, 2)]
    print(f"  按模长排序        : {sorted(vecs)}")


# =====================================================================
# 六、上下文管理器 __enter__/__exit__ + __call__
# =====================================================================
class Timer:
    """简易计时器：演示 __enter__/__exit__ 与 __call__。"""

    def __init__(self, name: str = "block") -> None:
        self.name = name
        self._start = 0.0

    def __enter__(self) -> "Timer":
        import time
        self._start = time.perf_counter()
        print(f"  [Timer] 进入 {self.name}")
        return self  # as 后的变量拿到这个对象

    def __exit__(self, exc_type, exc, tb) -> None:
        import time
        elapsed = time.perf_counter() - self._start
        print(f"  [Timer] 退出 {self.name}，耗时 {elapsed:.6f}s")

    def __call__(self, n: int) -> int:
        """让实例像函数一样可调用：Timer()(5)。"""
        return n * n


def demo_context_and_call() -> None:
    print("\n== 六、上下文管理器与 __call__ ==")
    with Timer("计算平方") as t:
        total = sum(i * i for i in range(1000))
    print(f"  with 内计算结果 = {total}")
    print(f"  t(5) 调用实例   = {t(5)}")


# =====================================================================
# 七、dataclass：Point
# =====================================================================
@dataclass
class Point:
    """二维点：dataclass 自动生成 __init__/__repr__/__eq__。"""

    x: float
    y: float = 0.0                                # 默认值
    tags: list[str] = field(default_factory=list)  # 可变默认值必须用 field


@dataclass(frozen=True)
class Color:
    """颜色：frozen=True 不可变，自动可哈希，能当 dict 键。"""

    r: int
    g: int
    b: int


def demo_dataclass() -> None:
    print("\n== 七、dataclass ==")
    p1 = Point(1.0, 2.0, tags=["a", "b"])
    p2 = Point(1.0, 2.0, tags=["a", "b"])
    p3 = Point(3.0)
    print(f"  p1 = {p1}")
    print(f"  p1 == p2 ? {p1 == p2}")  # dataclass 自动按字段比较
    print(f"  p3.tags 默认空列表：{p3.tags}")
    # frozen dataclass
    red = Color(255, 0, 0)
    print(f"  Color(red) = {red}, hash = {hash(red)}")
    try:
        red.r = 128  # type: ignore[misc]
    except Exception as e:
        print(f"  修改 frozen 实例失败（预期）：{type(e).__name__}: {e}")


# =====================================================================
# 八、多继承与 MRO
# =====================================================================
class A:
    def hi(self) -> str:
        return "A.hi"


class B:
    def hi(self) -> str:
        return "B.hi"

    def extra(self) -> str:
        return "B.extra"


class C(A, B):
    """多继承：MRO 决定方法查找顺序。"""

    def show_mro(self) -> str:
        return " -> ".join(cls.__name__ for cls in type(self).__mro__)


def demo_mro() -> None:
    print("\n== 八、多继承与 MRO ==")
    c = C()
    print(f"  c.hi()   = {c.hi()}")  # A.hi（A 在前）
    print(f"  c.extra()= {c.extra()}")  # 从 B 继承
    print(f"  MRO      = {c.show_mro()}")


# =====================================================================
# 九、组合 vs 继承
# =====================================================================
class Engine:
    def __init__(self, power: int) -> None:
        self.power = power

    def start(self) -> str:
        return f"{self.power}马力引擎启动"


class Wheel:
    def __init__(self, size: int) -> None:
        self.size = size


class Car:
    """组合：Car 拥有 Engine 和 Wheel，而不是继承它们。"""

    def __init__(self, power: int, wheel_size: int) -> None:
        self.engine = Engine(power)        # 组合
        self.wheels = [Wheel(wheel_size) for _ in range(4)]

    def start(self) -> str:
        return f"{self.engine.start()}，{len(self.wheels)}个轮子就位，出发！"


def demo_composition() -> None:
    print("\n== 九、组合 vs 继承 ==")
    car = Car(150, 17)
    print(f"  {car.start()}")
    print("  （Car 不是一种 Engine，而是拥有 Engine，所以用组合更合适）")


# =====================================================================
# 主流程
# =====================================================================
def main() -> None:
    demo_inheritance_polymorphism()
    demo_encapsulation()
    demo_methods()
    demo_abc()
    demo_special_methods()
    demo_context_and_call()
    demo_dataclass()
    demo_mro()
    demo_composition()
    print("\n✅ demo 运行完成。接下来请打开 exercises.py 完成练习。")


if __name__ == "__main__":
    main()
