# 课程 06 · 面向对象编程（OOP）

面向对象编程（Object-Oriented Programming，OOP）是 Python 最主要的编程范式之一。它通过 **类（class）** 与 **对象（object）** 把数据与操作数据的行为打包到一起，让代码更易复用、扩展和维护。本课程覆盖类、对象、封装、继承、多态、特殊方法、dataclass、类型注解、组合等核心概念。

## 学习目标

- 理解类与对象，区分实例属性与类属性
- 掌握三种方法：实例方法、`@classmethod`、`@staticmethod`
- 用 `_x` / `__x` 与 `@property` 实现封装
- 用继承、`super()`、MRO 理解方法查找
- 理解多态与鸭子类型
- 用 `abc.ABC` / `abstractmethod` 定义抽象基类
- 重写常见特殊方法（魔术方法）
- 用 `@dataclass` 简化数据类
- 给类加类型注解
- 区分组合与继承的使用场景

## 一、类与对象

`class` 是模板，对象（实例）是按模板造出来的具体个体。`__init__` 是初始化方法，`self` 指向当前实例。

```python
class Dog:
    species = "Canis lupus familiaris"  # 类属性，所有实例共享

    def __init__(self, name: str, age: int) -> None:
        self.name = name  # 实例属性，每个实例独有
        self.age = age

d = Dog("旺财", 3)
print(d.name, d.age)            # 旺财 3
print(Dog.species)              # Canis lupus familiaris
```

**实例属性 vs 类属性**：实例属性写在 `__init__` 里通过 `self.x = ...` 设置；类属性直接写在 class 体里，所有实例共享，访问时既可 `Dog.species` 也可 `d.species`。

## 二、三种方法

```python
class Counter:
    total = 0  # 类属性，统计创建了多少实例

    def __init__(self) -> None:
        Counter.total += 1
        self.count = 0

    def increment(self) -> None:
        """实例方法：第一个参数是 self，能访问实例和类。"""
        self.count += 1

    @classmethod
    def get_total(cls) -> int:
        """类方法：第一个参数是 cls（类本身），常用于工厂方法/统计。"""
        return cls.total

    @staticmethod
    def help() -> str:
        """静态方法：没有 self/cls，相当于放在类命名空间里的普通函数。"""
        return "Counter 用于计数"
```

记忆要点：
- 实例方法 → 操作实例状态
- 类方法 → 操作类级状态、做工厂方法
- 静态方法 → 与类相关但不需 self/cls 的工具函数

## 三、封装

Python 没有真正的访问控制，靠**约定**：
- `_x`：约定为"内部使用"，外部仍可访问
- `__x`：触发**名称改写（name mangling）**，实际变成 `_ClassName__x`，避免子类同名冲突
- `@property`：把方法伪装成属性，配合 setter 做校验

```python
class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner = owner
        self._balance = balance        # 约定私有
        self.__secret = "bank-internal" # 名称改写 -> _BankAccount__secret

    @property
    def balance(self) -> float:
        """读取余额（只读属性）。"""
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("存款金额必须为正")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        if amount > self._balance:
            raise ValueError("余额不足")
        self._balance -= amount
```

`@property` 还能定义 setter：

```python
class Person:
    @property
    def age(self) -> int:
        return self._age

    @age.setter
    def age(self, value: int) -> None:
        if value < 0:
            raise ValueError("年龄不能为负")
        self._age = value
```

## 四、继承

```python
class Animal:
    def __init__(self, name: str) -> None:
        self.name = name

    def speak(self) -> str:
        return f"{self.name} 发出声音"

class Dog(Animal):
    def __init__(self, name: str, breed: str) -> None:
        super().__init__(name)   # 调用父类初始化
        self.breed = breed

    def speak(self) -> str:      # 重写父类方法
        return f"{self.name}（{self.breed}）说：汪汪！"
```

- **`super()`**：调用父类（MRO 中的下一个类）的方法
- **MRO**（Method Resolution Order，方法解析顺序）：决定多继承下查找方法的顺序，可用 `ClassName.__mro__` 或 `ClassName.mro()` 查看，Python 3 用 C3 线性化算法

**多继承**：

```python
class A:
    def hi(self) -> str: return "A"

class B:
    def hi(self) -> str: return "B"

class C(A, B):
    pass

print(C.__mro__)        # (<class 'C'>, <class 'A'>, <class 'B'>, <class 'object'>)
print(C().hi())         # A（按 MRO 顺序找到的第一个）
```

## 五、多态与鸭子类型

**多态**：同一接口，不同实现。Python 是动态类型语言，"多态"靠 **鸭子类型** 实现——只要对象有需要的方法/属性，就当成那种类型用，不关心它的真实类。

```python
def make_speak(animal) -> str:
    return animal.speak()   # 不关心 animal 是什么，只要有 speak() 就行

class Duck:
    def speak(self) -> str: return "嘎嘎"

make_speak(Dog("旺财", "土狗"))  # 旺财（土狗）说：汪汪！
make_speak(Duck())              # 嘎嘎
```

> "走起来像鸭子、叫起来像鸭子，那它就是鸭子。"

## 六、抽象基类 abc

抽象基类（Abstract Base Class）用 `abc.ABC` + `@abstractmethod` 强制子类实现某些方法。直接实例化抽象类会报错。

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        ...

    @abstractmethod
    def perimeter(self) -> float:
        ...

class Circle(Shape):
    def __init__(self, r: float) -> None:
        self.r = r

    def area(self) -> float:
        return 3.14159 * self.r ** 2

    def perimeter(self) -> float:
        return 2 * 3.14159 * self.r

# Shape()  # 报错：Can't instantiate abstract class
Circle(2).area()  # ✅ 子类实现了全部抽象方法，可以实例化
```

## 七、特殊方法（魔术方法）

特殊方法以双下划线包围，让自定义类支持内置操作。

| 方法 | 触发场景 |
| ---- | -------- |
| `__str__` | `str(obj)` / `print(obj)`，给人看 |
| `__repr__` | `repr(obj)` / 调试输出，给开发者看，最好能"复制即可重建" |
| `__eq__` / `__lt__` | `==` / `<`，配合可实现排序 |
| `__hash__` | `hash(obj)`，可哈希才能当 dict 键/放 set |
| `__len__` | `len(obj)` |
| `__getitem__` | `obj[key]` 索引/切片 |
| `__iter__` / `__next__` | `for x in obj` |
| `__call__` | `obj(...)` 像函数一样调用 |
| `__enter__` / `__exit__` | `with obj as x:` 上下文管理器 |

```python
class Vector:
    def __init__(self, x: float, y: float) -> None:
        self.x, self.y = x, y

    def __add__(self, other: "Vector") -> "Vector":
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __repr__(self) -> str:
        return f"Vector({self.x}, {self.y})"

Vector(1, 2) + Vector(3, 4)   # Vector(4, 6)
Vector(1, 2) == Vector(1, 2)  # True
```

## 八、dataclass 装饰器

`@dataclass` 自动生成 `__init__` / `__repr__` / `__eq__` 等，适合"主要用来存数据"的类。

```python
from dataclasses import dataclass, field

@dataclass
class Point:
    x: float
    y: float = 0.0              # 默认值
    tags: list[str] = field(default_factory=list)  # 可变默认值必须用 field

@dataclass(frozen=True)         # 不可变，可哈希，能当 dict 键
class Color:
    r: int
    g: int
    b: int
```

- `field(default_factory=...)`：给可变默认值（list/dict）避免"所有实例共享同一对象"陷阱
- `frozen=True`：实例不可变，自动生成 `__hash__`

## 九、类型注解与类

```python
class ShoppingCart:
    def __init__(self) -> None:
        self.items: list[str] = []          # 实例属性注解

    def add(self, item: str) -> "ShoppingCart":  # 返回自身类型用字符串前向引用
        self.items.append(item)
        return self
```

类内部引用自身类型可用字符串字面量（`"ShoppingCart"`）做前向引用，Python 3.11+ 也可 `from __future__ import annotations` 后直接写 `ShoppingCart`。

## 十、组合 vs 继承

- **继承**（is-a）：Dog *是一种* Animal
- **组合**（has-a）：Car *有一个* Engine

> 优先用组合，把继承留给真正的"是一种"关系，避免脆弱的深层继承链。

```python
class Engine:
    def start(self) -> str: return "引擎启动"

class Car:
    def __init__(self) -> None:
        self.engine = Engine()   # 组合：Car 拥有 Engine

    def start(self) -> str:
        return self.engine.start() + "，汽车行驶"
```

## 运行方式

```powershell
cd d:\python-learning\06-oop
uv run demo.py
```

## 练习

见 [exercises.py](exercises.py)，按提示完成 TODO。练习包括：
1. 实现图书馆藏书系统（Book + Library）
2. 自定义队列类 `MyQueue`（实现 `__len__` / `__iter__`）
3. 让对象可索引：实现 `__getitem__`
4. 用 dataclass 表示学生并排序
