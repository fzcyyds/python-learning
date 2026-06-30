"""课程 07 · 文件与异常 示例代码

运行方式（确保在 07-files-exceptions 目录下）：
    uv run demo.py

本脚本演示 pathlib 创建临时目录、文件读写、JSON 读写、
常见异常捕获、自定义业务异常、contextlib.contextmanager 计时器等。
全部用标准库实现，会在临时目录里创建文件并清理。
"""
from __future__ import annotations

import csv
import json
import os
import sys
import tempfile
import time
from contextlib import contextmanager
from pathlib import Path

# Windows 控制台默认 GBK，遇到 emoji/中文会 UnicodeEncodeError
# 强制 stdout/stderr 用 UTF-8，是跨平台脚本的标准做法
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# =====================================================================
# 一、pathlib 基础 + 临时目录创建与文件读写
# =====================================================================
def demo_pathlib_basic() -> Path:
    """演示 pathlib 路径操作，创建临时工作目录并返回。"""
    print("== 一、pathlib 基础与临时目录 ==")
    # 用 tempfile 建一个临时目录，避免污染项目
    workdir = Path(tempfile.mkdtemp(prefix="py07_"))
    print(f"  临时工作目录：{workdir}")

    # 路径拼接：/ 运算符
    data_dir = workdir / "data"
    data_dir.mkdir(parents=True, exist_ok=True)  # 递归创建

    # 路径属性
    f = data_dir / "hello.txt"
    print(f"  目标文件路径：{f}")
    print(f"    name   = {f.name}")       # hello.txt
    print(f"    stem   = {f.stem}")        # hello
    print(f"    suffix = {f.suffix}")      # .txt
    print(f"    parent = {f.parent.name}") # data
    print(f"    exists = {f.exists()}")    # False

    # 一次性写文本（write_text 自动编码）
    f.write_text("你好，世界\n这是第二行\n", encoding="utf-8")
    print(f"  写入后 exists = {f.exists()}")

    # 一次性读文本
    content = f.read_text(encoding="utf-8")
    print(f"  read_text 内容：\n{_indent(content)}")

    # iterdir 列目录
    print(f"  data_dir 内文件：{[p.name for p in data_dir.iterdir()]}")
    # glob 通配
    print(f"  glob('*.txt')    ：{[p.name for p in workdir.glob('*.txt')]}")
    print(f"  rglob('*.txt')   ：{[p.name for p in workdir.rglob('*.txt')]}")
    return workdir


def _indent(text: str, n: int = 2) -> str:
    """把多行文本每行前加 n 个空格，便于嵌套打印。"""
    pad = " " * n
    return "\n".join(pad + line for line in text.splitlines())


# =====================================================================
# 二、open 模式与 with 上下文管理器（文本 + 二进制）
# =====================================================================
def demo_open_modes(workdir: Path) -> None:
    print("\n== 二、open 模式与 with ==")
    f = workdir / "modes.txt"

    # w 模式：覆盖写
    with open(f, "w", encoding="utf-8") as fh:
        fh.write("第一行\n")
        fh.write("第二行\n")
    print(f"  w 模式写入后：{f.read_text(encoding='utf-8').splitlines()}")

    # a 模式：追加
    with open(f, "a", encoding="utf-8") as fh:
        fh.write("第三行（追加）\n")
    print(f"  a 模式追加后：{f.read_text(encoding='utf-8').splitlines()}")

    # 逐行读（内存友好）
    with open(f, "r", encoding="utf-8") as fh:
        lines = [line.rstrip() for line in fh]
    print(f"  逐行读取     ：{lines}")

    # readlines 一次读所有行
    with open(f, "r", encoding="utf-8") as fh:
        print(f"  readlines    ：{[s.rstrip() for s in fh.readlines()]}")

    # 二进制模式：写入字节再读回
    bin_f = workdir / "data.bin"
    with open(bin_f, "wb") as fh:
        fh.write(b"\x48\x49\x21")  # "HI!"
    with open(bin_f, "rb") as fh:
        raw = fh.read()
    print(f"  二进制读回   ：{raw} -> 解码 {raw.decode('ascii')}")

    # x 模式：独占创建，已存在则报错
    try:
        with open(f, "x", encoding="utf-8") as fh:
            fh.write("不会执行")
    except FileExistsError as e:
        print(f"  x 模式遇到已存在文件（预期）：{type(e).__name__}")


# =====================================================================
# 三、os 与 os.path 对比 pathlib
# =====================================================================
def demo_os_vs_pathlib(workdir: Path) -> None:
    print("\n== 三、os / os.path 与 pathlib 对比 ==")
    p = workdir / "data" / "hello.txt"
    print(f"  路径对象：{p}")
    print(f"  os.path.exists        : {os.path.exists(p)}")
    print(f"  Path.exists()         : {p.exists()}")
    print(f"  os.path.basename      : {os.path.basename(p)}")
    print(f"  Path.name             : {p.name}")
    print(f"  os.path.dirname       : {os.path.dirname(p)}")
    print(f"  Path.parent           : {p.parent}")
    print(f"  os.path.splitext      : {os.path.splitext(p)}")
    print(f"  (Path.stem, suffix)   : ({p.stem!r}, {p.suffix!r})")
    print(f"  os.path.join          : {os.path.join('a', 'b', 'c.txt')}")
    print(f"  Path /                : {Path('a') / 'b' / 'c.txt'}")
    print(f"  os.getcwd()           : {os.getcwd()}")
    print(f"  Path.cwd()            : {Path.cwd()}")


# =====================================================================
# 四、编码问题演示
# =====================================================================
def demo_encoding(workdir: Path) -> None:
    print("\n== 四、编码问题 ==")
    f = workdir / "enc.txt"
    f.write_text("你好 Python 🐍", encoding="utf-8")
    # 正确读法
    print(f"  UTF-8 读取    : {f.read_text(encoding='utf-8')}")
    # errors 参数演示：用错误编码读，ignore/replace 不报错但乱码
    replaced = f.read_text(encoding="ascii", errors="replace")
    print(f"  ascii+replace : {replaced}")
    ignored = f.read_text(encoding="ascii", errors="ignore")
    print(f"  ascii+ignore  : {ignored!r}")
    # strict 会抛 UnicodeDecodeError
    try:
        f.read_text(encoding="ascii", errors="strict")
    except UnicodeDecodeError as e:
        print(f"  ascii+strict  : {type(e).__name__}（预期，因为含中文/emoji）")


# =====================================================================
# 五、CSV 读写
# =====================================================================
def demo_csv(workdir: Path) -> None:
    print("\n== 五、CSV 读写 ==")
    f = workdir / "users.csv"
    # 写
    with open(f, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["name", "age", "city"])
        w.writerows([
            ["Alice", "30", "北京"],
            ["Bob", "25", "上海"],
            ["Carol", "28", "深圳"],
        ])
    # 读（reader）
    with open(f, "r", encoding="utf-8", newline="") as fh:
        reader = csv.reader(fh)
        header = next(reader)
        print(f"  表头：{header}")
        for row in reader:
            print(f"    行：{row}")
    # DictReader 按字段名访问
    with open(f, "r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            print(f"    DictReader：{row['name']} 年龄 {row['age']} 在 {row['city']}")


# =====================================================================
# 六、JSON 读写
# =====================================================================
def demo_json(workdir: Path) -> None:
    print("\n== 六、JSON 读写 ==")
    data = {
        "project": "python-learning",
        "version": 0.7,
        "tags": ["基础", "进阶"],
        "active": True,
        "author": None,
    }
    # dumps -> 字符串
    s = json.dumps(data, ensure_ascii=False, indent=2)
    print(f"  dumps 结果：\n{_indent(s)}")
    # loads <- 字符串
    obj = json.loads(s)
    print(f"  loads 回来：project={obj['project']}, tags={obj['tags']}")

    # dump/load 文件
    f = workdir / "config.json"
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
    with open(f, "r", encoding="utf-8") as fh:
        loaded = json.load(fh)
    print(f"  文件读写    ：{loaded['project']} v{loaded['version']}")

    # JSON 解析错误演示
    try:
        json.loads("{不是合法 json")
    except json.JSONDecodeError as e:
        print(f"  解析非法 JSON（预期）：{type(e).__name__}: {e}")


# =====================================================================
# 七、异常体系与 try/except/else/finally
# =====================================================================
def demo_exceptions() -> None:
    print("\n== 七、异常体系与 try/except/else/finally ==")
    # 异常层级
    print(f"  ZeroDivisionError 是 Exception 子类：{issubclass(ZeroDivisionError, Exception)}")
    print(f"  KeyboardInterrupt 是 Exception 子类：{issubclass(KeyboardInterrupt, Exception)}")  # False
    print(f"  KeyboardInterrupt 是 BaseException 子类：{issubclass(KeyboardInterrupt, BaseException)}")

    # 捕获除零
    print("\n  -- 除零异常 --")
    try:
        result = 10 / 0
    except ZeroDivisionError as e:
        print(f"    捕获：{type(e).__name__}: {e}")

    # 捕获索引错误
    print("\n  -- 索引错误 --")
    try:
        [1, 2, 3][10]
    except IndexError as e:
        print(f"    捕获：{type(e).__name__}: {e}")

    # 捕获键错误
    print("\n  -- 键错误 --")
    try:
        {"a": 1}["b"]
    except KeyError as e:
        print(f"    捕获：{type(e).__name__}: 缺少键 {e!s}")

    # 一次捕获多种异常（用 lambda 惰性求值，避免在构造列表时就抛错）
    print("\n  -- 多种异常 --")
    operations = [
        lambda: int("abc"),   # ValueError
        lambda: 1 / 0,        # ZeroDivisionError
        lambda: [1][5],       # IndexError
    ]
    for op in operations:
        try:
            op()
        except (ValueError, ZeroDivisionError, IndexError) as e:
            print(f"    捕获：{type(e).__name__}: {e}")

    # try/except/else/finally 完整流程
    print("\n  -- 完整 try/except/else/finally --")
    for n in [2, 0]:
        try:
            r = 10 / n
        except ZeroDivisionError:
            print(f"    n={n}: except 分支")
        else:
            print(f"    n={n}: else 分支，结果 r={r}")
        finally:
            print(f"    n={n}: finally 总会执行")


# =====================================================================
# 八、自定义业务异常 + raise from 异常链
# =====================================================================
class BusinessError(Exception):
    """所有业务异常的基类。"""


class InvalidScoreError(BusinessError):
    """分数非法（0~100 之外）。"""

    def __init__(self, score: int, message: str = "分数必须在 0~100") -> None:
        self.score = score
        super().__init__(f"{message}: 得到 {score}")


def set_score(score: int) -> None:
    """设置分数，非法则抛 InvalidScoreError。"""
    if not isinstance(score, int):
        raise TypeError(f"score 必须是 int，得到 {type(score).__name__}")
    if not 0 <= score <= 100:
        raise InvalidScoreError(score)
    print(f"    设置分数成功：{score}")


def load_score_from_json(text: str) -> None:
    """从 JSON 解析分数，把 JSONDecodeError 包装成业务异常（异常链）。"""
    try:
        data = json.loads(text)
        set_score(int(data["score"]))
    except (json.JSONDecodeError, KeyError, TypeError) as e:
        # raise from 保留原始异常链
        raise BusinessError("加载分数失败") from e


def demo_custom_exception() -> None:
    print("\n== 八、自定义异常与异常链 ==")
    # 正常
    print("  -- 正常设置 --")
    set_score(88)

    # 非法分数
    print("  -- 非法分数 --")
    try:
        set_score(150)
    except InvalidScoreError as e:
        print(f"    捕获：{e} | score={e.score}")

    # 类型错误
    print("  -- 类型错误 --")
    try:
        set_score("abc")  # type: ignore[arg-type]
    except TypeError as e:
        print(f"    捕获：{e}")

    # 异常链：JSON 解析失败包装成业务异常
    print("  -- 异常链 raise from --")
    try:
        load_score_from_json("{非法 json}")
    except BusinessError as e:
        print(f"    业务异常：{e}")
        print(f"    原始原因：{type(e.__cause__).__name__}: {e.__cause__}")

    # 捕获基类也能捕获子类
    print("  -- 基类捕获子类 --")
    try:
        set_score(-5)
    except BusinessError as e:  # InvalidScoreError 是 BusinessError 子类
        print(f"    用基类捕获子类：{type(e).__name__}: {e}")


# =====================================================================
# 九、上下文管理器协议 __enter__/__exit__
# =====================================================================
class ManagedFile:
    """自己实现 __enter__/__exit__ 的上下文管理器：自动关闭文件。"""

    def __init__(self, path: Path, mode: str, encoding: str = "utf-8") -> None:
        self.path = path
        self.mode = mode
        self.encoding = encoding
        self._fh = None

    def __enter__(self) -> "ManagedFile":
        print(f"    [ManagedFile] 打开 {self.path.name}")
        self._fh = open(self.path, self.mode, encoding=self.encoding)
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        print(f"    [ManagedFile] 关闭 {self.path.name}"
              + (f"（发生异常：{exc_type.__name__}）" if exc_type else "（正常）"))
        if self._fh is not None:
            self._fh.close()
        # 返回 None/False -> 异常继续向上抛；返回 True -> 吞掉异常


def demo_context_protocol(workdir: Path) -> None:
    print("\n== 九、上下文管理器协议 __enter__/__exit__ ==")
    f = workdir / "managed.txt"
    f.write_text("hello managed file", encoding="utf-8")

    print("  -- 正常使用 --")
    with ManagedFile(f, "r") as mf:
        # 这里 mf 是 __enter__ 返回的对象（自身），实际文件在 mf._fh
        content = mf._fh.read()  # noqa: SLF001（教学演示用）
        print(f"    读取内容：{content}")

    print("  -- with 内抛异常，__exit__ 仍会执行 --")
    try:
        with ManagedFile(f, "r") as mf:
            raise RuntimeError("模拟出错了")
    except RuntimeError as e:
        print(f"    外层捕获：{e}")


# =====================================================================
# 十、contextlib.contextmanager 写计时器
# =====================================================================
@contextmanager
def timer(name: str):
    """用 contextmanager 装饰器实现的计时上下文管理器。

    yield 之前相当于 __enter__，yield 之后相当于 __exit__。
    finally 保证即使异常也能打印耗时。
    """
    start = time.perf_counter()
    print(f"    [timer] 进入 {name}")
    try:
        yield  # with ... as x 里的 x 会是 None（这里不传值）
    finally:
        elapsed = time.perf_counter() - start
        print(f"    [timer] 退出 {name}，耗时 {elapsed:.6f}s")


def demo_contextmanager() -> None:
    print("\n== 十、contextlib.contextmanager 计时器 ==")
    with timer("求和计算"):
        total = sum(range(1_000_000))
        print(f"    结果 = {total}")

    # 计时器内抛异常也能正确收尾
    print("  -- 异常也能收尾 --")
    try:
        with timer("会出错"):
            raise ValueError("故意出错")
    except ValueError as e:
        print(f"    外层捕获：{e}")


# =====================================================================
# 主流程
# =====================================================================
def main() -> None:
    workdir = demo_pathlib_basic()
    try:
        demo_open_modes(workdir)
        demo_os_vs_pathlib(workdir)
        demo_encoding(workdir)
        demo_csv(workdir)
        demo_json(workdir)
        demo_exceptions()
        demo_custom_exception()
        demo_context_protocol(workdir)
        demo_contextmanager()
    finally:
        # 清理临时目录（递归删除）
        import shutil
        shutil.rmtree(workdir, ignore_errors=True)
        print(f"\n  （已清理临时目录：{workdir}）")
    print("\n✅ demo 运行完成。接下来请打开 exercises.py 完成练习。")


if __name__ == "__main__":
    main()
