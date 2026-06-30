"""课程 02 · 基础语法 示例代码

运行方式（确保在 02-syntax-basics 目录下）：
    uv run demo.py

本脚本演示 Python 基础语法的全部核心知识点，分组输出、便于对照学习：
    变量与赋值、基本数据类型、类型转换、运算符、字符串、
    f-string 格式化、输入输出、类型注解、数字边界。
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
# 1. 变量与赋值
# ============================================================
def show_variables() -> None:
    section("1. 变量与赋值")

    # 基本赋值：变量名 = 值（无需声明类型，动态类型）
    name = "Alice"
    age = 18
    print(f"基本赋值：name = {name!r}, age = {age}")

    # 多变量同时赋值（一行给多个变量赋不同的值）
    x, y, z = 1, 2, 3
    print(f"多变量赋值：x={x}, y={y}, z={z}")

    # 链式赋值（同一个值赋给多个变量）
    a = b = c = 0
    print(f"链式赋值：a={a}, b={b}, c={c}")

    # 交换两个变量的值（Python 特性，无需临时变量）
    x, y = y, x
    print(f"交换后：x={x}, y={y}")

    # 解包赋值（列表/元组拆开赋值）
    first, second, third = [10, 20, 30]
    print(f"列表解包：first={first}, second={second}, third={third}")

    # 星号解包：把剩余元素收进一个列表
    head, *tail = [1, 2, 3, 4, 5]
    print(f"星号解包：head={head}, tail={tail}")

    print("\n变量命名规则：")
    print("  - 只能用字母、数字、下划线，且不能以数字开头")
    print("  - 区分大小写（age 与 Age 是不同变量）")
    print("  - 不能用关键字（如 if/for/while/class/def）")
    print("  - 约定：蛇形命名 snake_case；常量全大写 MAX_SIZE；类名驼峰 MyClass")


# ============================================================
# 2. 基本数据类型
# ============================================================
def show_data_types() -> None:
    section("2. 基本数据类型")

    # int：整数（Python 3 整数无大小限制，不会溢出）
    i: int = 42
    big = 10**50  # 大整数也能精确表示
    print(f"int  : {i} (类型 {type(i).__name__})")
    print(f"大整数: {big} (依然精确)")

    # float：浮点数（IEEE 754 双精度，约 15-17 位有效数字）
    f: float = 3.14
    sci = 1.5e3  # 科学计数法 = 1500.0
    print(f"float: {f} (类型 {type(f).__name__})")
    print(f"科学计数法 1.5e3 = {sci}")

    # str：字符串（详见字符串章节）
    s: str = "你好"
    print(f"str  : {s!r} (类型 {type(s).__name__})")

    # bool：布尔值，只有 True / False 两个值（是 int 的子类）
    flag: bool = True
    print(f"bool : {flag} (类型 {type(flag).__name__}, True+0={True + 0})")

    # NoneType：空值 None，表示“什么都没有”
    nothing: None = None
    print(f"None : {nothing!r} (类型 {type(nothing).__name__})")

    # 用 type() 查看类型，用 isinstance() 判断类型
    print(f"\ntype(42)        = {type(42).__name__}")
    print(f"isinstance(42, int) = {isinstance(42, int)}")


# ============================================================
# 3. 类型转换
# ============================================================
def show_type_conversion() -> None:
    section("3. 类型转换")

    # int()：转整数（截断小数；解析数字字符串）
    print(f"int(3.9)    = {int(3.9)}    # 截断小数部分")
    print(f"int('42')   = {int('42')!r}")
    print(f"int(True)   = {int(True)}")

    # float()：转浮点
    print(f"float(5)    = {float(5)}")
    print(f"float('3.14') = {float('3.14')}")

    # str()：转字符串（万物皆可 str）
    print(f"str(42)     = {str(42)!r}")
    print(f"str(3.14)   = {str(3.14)!r}")
    print(f"str(None)   = {str(None)!r}")

    # bool()：转布尔（0/空/None 为 False，其余为 True）
    print(f"bool(0)     = {bool(0)}    # 0 为 False")
    print(f"bool('')    = {bool('')}    # 空字符串为 False")
    print(f"bool([])    = {bool([])}    # 空列表为 False")
    print(f"bool(None)  = {bool(None)}")
    print(f"bool(1)     = {bool(1)}    # 非零为 True")
    print(f"bool('hi')  = {bool('hi')}    # 非空字符串为 True")
    print("\n记忆口诀：\"空与零即假，其余皆为真\"")


# ============================================================
# 4. 运算符
# ============================================================
def show_operators() -> None:
    section("4. 运算符")

    # 4.1 算术运算符
    print("【算术运算符】")
    print(f"  7 + 2  = {7 + 2}    # 加")
    print(f"  7 - 2  = {7 - 2}    # 减")
    print(f"  7 * 2  = {7 * 2}    # 乘")
    print(f"  7 / 2  = {7 / 2}    # 除（结果总是 float）")
    print(f"  7 // 2 = {7 // 2}    # 整除（向下取整）")
    print(f"  7 % 2  = {7 % 2}    # 取余")
    print(f"  7 ** 2 = {7 ** 2}    # 幂（2 的 7 次方写为 2**7）")
    print(f"  -7 // 2 = {-7 // 2}   # 注意负数整除向负无穷方向")

    # 4.2 比较运算符（结果都是 bool）
    print("\n【比较运算符】（返回 bool）")
    print(f"  3 == 3  = {3 == 3}   # 等于")
    print(f"  3 != 4  = {3 != 4}   # 不等于")
    print(f"  3 > 2   = {3 > 2}    # 大于")
    print(f"  3 < 2   = {3 < 2}    # 小于")
    print(f"  3 >= 3  = {3 >= 3}   # 大于等于")
    print(f"  3 <= 2  = {3 <= 2}   # 小于等于")
    print(f"  1 < 2 < 3 = {1 < 2 < 3}   # 链式比较（等价 1<2 and 2<3）")

    # 4.3 逻辑运算符
    print("\n【逻辑运算符】")
    print(f"  True and False = {True and False}   # 与：全真才真")
    print(f"  True or False  = {True or False}   # 或：有真即真")
    print(f"  not True       = {not True}   # 非：取反")
    # 短路求值与返回原值
    print(f"  0 or '默认值'  = {0 or '默认值'!r}   # or 返回第一个真值")
    print(f"  3 and 7        = {3 and 7}    # and 返回最后一个真值（都真时）")

    # 4.4 赋值运算符
    print("\n【赋值运算符】")
    n = 10
    n += 5   # 等价 n = n + 5
    print(f"  n=10; n+=5  -> {n}")
    n -= 3   # n = n - 3
    print(f"  n-=3        -> {n}")
    n *= 2   # n = n * 2
    print(f"  n*=2        -> {n}")
    n //= 4  # n = n // 4
    print(f"  n//=4       -> {n}")
    n **= 2  # n = n ** 2
    print(f"  n**=2       -> {n}")
    n %= 4   # n = n % 4
    print(f"  n%=4        -> {n}")

    # 4.5 成员运算符 in
    print("\n【成员运算符 in】")
    print(f"  3 in [1, 2, 3]        = {3 in [1, 2, 3]}")
    print(f"  4 not in [1, 2, 3]    = {4 not in [1, 2, 3]}")
    print(f"  'a' in 'apple'        = {'a' in 'apple'}")
    print(f"  'name' in {{'name': 1}} = {'name' in {'name': 1}}  # dict 检查的是 key")

    # 4.6 身份运算符 is（比较对象标识/内存地址）
    print("\n【身份运算符 is】")
    print("  is 比较两个对象是否是同一个对象（内存地址相同）")
    print("  == 比较两个对象的值是否相等")
    a_list = [1, 2]
    b_list = [1, 2]
    print(f"  a=[1,2]; b=[1,2]")
    print(f"  a == b  = {a_list == b_list}   # 值相等")
    print(f"  a is b  = {a_list is b_list}   # 但不是同一个对象")
    print(f"  a is a  = {a_list is a_list}   # 同一对象")
    # 小整数缓存：[-5, 257) 范围内的整数会被缓存
    p, q = 100, 100
    print(f"  p=100; q=100; p is q = {p is q}   # 小整数缓存使然")
    print("  约定：与 None 比较一律用 `x is None`，不要用 == None")


# ============================================================
# 5. 字符串
# ============================================================
def show_strings() -> None:
    section("5. 字符串")

    # 5.1 引号与定义
    print("【5.1 引号与定义】")
    s1 = '单引号'
    s2 = "双引号"
    s3 = '''三引号
可跨行'''
    s4 = """三引号也能用双引号"""
    print(f"  {s1!r} / {s2!r} / {s3!r} / {s4!r}")

    # 5.2 转义字符
    print("\n【5.2 转义字符】")
    print(f"  '换行\\n制表\\t引号\\'结尾' -> {'换行\n制表\t引号\'结尾'}")
    print(f"  反斜杠本身要写 \\\\，例如路径 'C:\\\\Users'")

    # 5.3 原始字符串 r""（不转义，常用于正则、路径）
    print("\n【5.3 原始字符串 r\"\"]")
    print(f"  r'C:\\Users\\name' = {r'C:\Users\name'!r}")
    print("  注意：原始字符串里反斜杠仍是字符，结尾不能是单个反斜杠")

    # 5.4 拼接与重复
    print("\n【5.4 拼接与重复】")
    print(f"  'Py' + 'thon'      = {'Py' + 'thon'}        # + 拼接")
    print(f"  'ab' * 3           = {'ab' * 3}        # * 重复")
    print(f"  'a' 'b' 'c'        = {'a' 'b' 'c'}          # 字面量相邻自动拼接")

    # 5.5 索引与切片
    print("\n【5.5 索引与切片】")
    s = "Python"
    print(f"  s = {s!r}")
    print(f"  s[0]    = {s[0]!r}    # 第一个字符（索引从 0 开始）")
    print(f"  s[-1]   = {s[-1]!r}    # 最后一个字符（负索引从末尾数）")
    print(f"  s[0:3]  = {s[0:3]!r}   # 切片 [起:止)（含起不含止）")
    print(f"  s[2:]   = {s[2:]!r}   # 省略止：到末尾")
    print(f"  s[:4]   = {s[:4]!r}   # 省略起：从头开始")
    print(f"  s[::2]  = {s[::2]!r}   # 步长为 2")
    print(f"  s[::-1] = {s[::-1]!r}   # 步长 -1：反转字符串")

    # 5.6 常用方法
    print("\n【5.6 常用方法】")
    raw = "  Hello, World  "
    print(f"  '{raw}'.strip()        = {raw.strip()!r}        # 去两端空白")
    print(f"  '{raw}'.lstrip()       = {raw.lstrip()!r}        # 去左侧空白")
    print(f"  'a,b,c'.split(',')     = {'a,b,c'.split(',')!r}      # 按分隔符拆成列表")
    print(f"  '-'.join(['2026','06','30']) = {'-'.join(['2026', '06', '30'])!r}  # 列表拼成字符串")
    print(f"  'hello'.replace('l', 'L')    = {'hello'.replace('l', 'L')!r}")
    print(f"  'hello'.upper()              = {'hello'.upper()!r}")
    print(f"  'HELLO'.lower()              = {'HELLO'.lower()!r}")
    print(f"  'hello'.find('l')            = {'hello'.find('l')}         # 找到返回索引")
    print(f"  'hello'.find('z')            = {'hello'.find('z')}         # 找不到返回 -1")
    print(f"  'hello'.startswith('he')     = {'hello'.startswith('he')}")
    print(f"  'hello'.endswith('lo')       = {'hello'.endswith('lo')}")
    # 5.7 str.format 方法
    print("\n【5.7 str.format() 方法】（f-string 之前的主流写法）")
    print(f"  '{{}}-{{}}'.format('a', 'b')          = {'{}-{}'.format('a', 'b')}")
    print(f"  '{{0}}-{{1}}-{{0}}'.format('a','b')   = {'{0}-{1}-{0}'.format('a', 'b')}")
    print(f"  '{{name}}'.format(name='Alice')     = {'{name}'.format(name='Alice')}")
    print("  日常推荐用 f-string，更简洁（见下节）")


# ============================================================
# 6. f-string 格式化
# ============================================================
def show_fstring() -> None:
    section("6. f-string 格式化")

    name = "Alice"
    score = 3.14159
    print(f"  f'你好，{{name}}'        = {f'你好，{name}'}")
    print(f"  f'分数={{score:.2f}}'     = {f'分数={score:.2f}'}       # 保留 2 位小数")
    print(f"  f'{{score:.4f}}'         = {f'{score:.4f}'}       # 保留 4 位小数")
    print(f"  f'{{123.456:.1f}}'       = {f'{123.456:.1f}'}       # 1 位小数（四舍五入）")

    # 对齐与填充：:>右对齐 :<左对齐 :^居中
    print("\n  【对齐】")
    print(f"  f'{{'hi':>10}}'  = {f'{'hi':>10}'!r}    # 右对齐，宽度 10")
    print(f"  f'{{'hi':<10}}'  = {f'{'hi':<10}'!r}    # 左对齐")
    print(f"  f'{{'hi':^10}}'  = {f'{'hi':^10}'!r}    # 居中")

    # 填充字符
    print("\n  【填充字符】")
    print(f"  f'{{42:0>5}}'    = {f'{42:0>5}'!r}    # 用 0 左填充到 5 位")
    print(f"  f'{{42:_^7}}'   = {f'{42:_^7}'!r}    # 用 _ 居中填充到 7 位")

    # 百分比、千分位、科学计数
    print("\n  【百分比/千分位/科学计数】")
    print(f"  f'{{0.875:.1%}}'   = {f'{0.875:.1%}'}       # 百分比，1 位小数")
    print(f"  f'{{1234567:,}}'   = {f'{1234567:,}'}    # 千分位逗号")
    print(f"  f'{{12345.678:e}}' = {f'{12345.678:e}'}   # 科学计数法")

    # 表达式与调试 = （Python 3.8+）
    print("\n  【表达式与调试 =】")
    print(f"  f'{{1 + 2 * 3}}'      = {f'{1 + 2 * 3}'}")
    print(f"  f'{{name=}}'        = {f'{name=}'}        # 自动 变量名=值")
    print(f"  f'{{name=!r}}'      = {f'{name=!r}'}      # !r 用 repr 形式")


# ============================================================
# 7. 输入输出：input() 与 print()
# ============================================================
def show_io() -> None:
    section("7. 输入输出：input() 与 print()")

    # print 的 sep/end 参数
    print("【print 的 sep / end 参数】")
    print("hello", "world", "python")               # 默认用空格分隔
    print("hello", "world", "python", sep="-")        # sep 指定分隔符
    print("hello", "world", "python", sep="-", end="!!!\n")  # end 指定结尾
    print("同一行", end=" ")                          # 结尾用空格（不换行）
    print("继续")

    # print 多个值默认空格分隔，可改 sep 为空串实现无间隔拼接
    print("2026", "06", "30", sep="")

    # input() 总是返回字符串
    print("\n【input() 函数】")
    print("  用法：name = input('请输入姓名：')   # 返回值始终是 str")
    print("  若要数字，需要自行转换：age = int(input('年龄：'))")
    print("  注意：demo 不调用 input() 以免阻塞，下面模拟转换过程")

    # 模拟 input 返回的字符串转数字（演示转换与校验思路）
    simulated_input = " 25 "
    cleaned = simulated_input.strip()
    age = int(cleaned)
    print(f"  模拟 input 得到 {simulated_input!r} -> strip 后 {cleaned!r} -> int 后 {age}")


# ============================================================
# 8. 类型注解基础
# ============================================================
def show_type_hints() -> None:
    section("8. 类型注解基础")

    # 变量注解：变量名: 类型 = 值（注解不影响运行，仅供阅读和工具检查）
    count: int = 10
    price: float = 9.99
    label: str = "商品"
    enabled: bool = True
    print(f"  count: int   = {count}")
    print(f"  price: float = {price}")
    print(f"  label: str   = {label!r}")
    print(f"  enabled: bool = {enabled}")

    # 函数注解：参数注解 + 返回值注解（-> 类型）
    def add(a: int, b: int) -> int:
        """两个整数相加，返回整数。"""
        return a + b

    print(f"\n  def add(a: int, b: int) -> int: ...")
    print(f"  add(3, 4) = {add(3, 4)}")

    # 注解不强制，运行时不报错（即便传错类型）
    print(f"  add('a', 'b') = {add('a', 'b')!r}  # 注解不限制运行，但工具会警告")

    # 用 typing 查看注解
    print(f"\n  add.__annotations__ = {add.__annotations__}")
    print("  提示：注解是给人和静态检查工具（mypy/Pyright）看的，解释器不强制")


# ============================================================
# 9. 数字边界：整数无上限与浮点精度
# ============================================================
def show_number_limits() -> None:
    section("9. 数字边界：整数无上限与浮点精度")

    # Python 3 的 int 没有上限（任意精度），不像 C/Java 会溢出
    print("【int 任意精度】")
    print(f"  sys.int_info = {sys.int_info}")
    print(f"  10**50 = {10 ** 50}   # 不会溢出")
    print("  说明：bits_per_digit=30 表示每个'数字位'用 30 位存储，无上限")

    # 浮点数精度问题：IEEE 754 双精度的固有限制
    print("\n【浮点数精度问题】")
    result = 0.1 + 0.2
    print(f"  0.1 + 0.2 = {result}   # 不是 0.3！")
    print(f"  0.1 + 0.2 == 0.3 ? {result == 0.3}")
    print(f"  原因：0.1/0.2 在二进制下是无限循环小数，存储有舍入误差")

    # 正确比较浮点数：用容差（绝对差 < 某小值）
    import math
    almost_equal = math.isclose(result, 0.3)
    print(f"  math.isclose(0.1+0.2, 0.3) = {almost_equal}   # 推荐用 isclose 比较")

    # 浮点数范围
    print(f"\n  sys.float_info.max = {sys.float_info.max:.3e}   # 最大有限浮点数")
    print(f"  sys.float_info.epsilon = {sys.float_info.epsilon}   # 最小可表示差")

    # 精确计算用 decimal
    print("\n【精确小数：decimal】")
    from decimal import Decimal
    print(f"  Decimal('0.1') + Decimal('0.2') = {Decimal('0.1') + Decimal('0.2')}   # 精确")


def main() -> None:
    print("课程 02 · Python 基础语法 演示")
    show_variables()
    show_data_types()
    show_type_conversion()
    show_operators()
    show_strings()
    show_fstring()
    show_io()
    show_type_hints()
    show_number_limits()
    print("\n" + "=" * 60)
    print("✅ demo 运行完成。接下来请打开 exercises.py 完成练习。")


if __name__ == "__main__":
    main()
