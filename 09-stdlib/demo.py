"""课程 09 · 常用标准库 示例代码

运行方式（确保在 09-stdlib 目录下）：
    uv run demo.py
    uv run demo.py --name 小明 --code-len 8 -v

本脚本用"小工具集"把常用标准库串起来：argparse 接收参数、logging 记录日志、
re 提取文本中的邮箱和手机号、Counter 统计词频、datetime 计算年龄、
random 生成验证码、json 保存结果到临时文件、shutil/tempfile 演示文件操作。
所有代码仅用标准库。
"""
from __future__ import annotations

import sys

# Windows 控制台默认 GBK，强制 UTF-8 避免中文/emoji 报错
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

import argparse
import collections
import datetime as dt
import functools
import itertools
import json
import logging
import math
import os
import random
import re
import shutil
import tempfile
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple, TypeVar, Union


# ============================================================
# 配置 logging（基本配置、等级、格式化）
# ============================================================
def setup_logging(verbose: bool = False) -> None:
    """配置根 logger。basicConfig 只在第一次调用生效。"""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)-7s | %(message)s",
        datefmt="%H:%M:%S",
    )


# ============================================================
# os / sys / pathlib
# ============================================================
def demo_os_sys_pathlib() -> None:
    logging.info("== os / sys / pathlib ==")
    # os：环境变量
    user = os.getenv("USERNAME") or os.getenv("USER")
    logging.info(f"os.getenv 用户: {user}")
    logging.info(f"os.pathsep={os.pathsep!r}  os.name={os.name!r}")

    # sys：argv / path / modules / platform
    logging.info(f"sys.platform={sys.platform}, argv={sys.argv[1:]}")
    logging.info(f"sys.path 前 2 项: {sys.path[:2]}")
    logging.info(f"已加载模块数: {len(sys.modules)}")

    # pathlib：路径操作（与课程 07 呼应，这里聚焦实战）
    p = Path("demo.py")
    logging.info(
        f"Path('demo.py').resolve()={p.resolve()}, "
        f"exists={p.exists()}, suffix={p.suffix}, stem={p.stem}"
    )


# ============================================================
# math
# ============================================================
def demo_math() -> None:
    logging.info("== math ==")
    logging.info(f"ceil(2.3)={math.ceil(2.3)}, floor(2.7)={math.floor(2.7)}")
    logging.info(f"sqrt(16)={math.sqrt(16)}, log(e)={math.log(math.e):.2f}")
    logging.info(f"pi={math.pi:.4f}, e={math.e:.4f}")
    logging.info(f"factorial(5)={math.factorial(5)}, gcd(12,8)={math.gcd(12, 8)}")


# ============================================================
# random：生成验证码
# ============================================================
def gen_verify_code(length: int = 6) -> str:
    """生成数字验证码。"""
    rng = random.Random()  # 独立实例，避免影响全局 random 状态
    return "".join(rng.choices("0123456789", k=length))


def demo_random() -> None:
    logging.info("== random ==")
    random.seed(42)  # 设种子可复现结果
    logging.info(f"random()={random.random():.3f}, randint(1,100)={random.randint(1, 100)}")
    logging.info(f"choice(['a','b','c'])={random.choice(['a', 'b', 'c'])}")
    logging.info(f"sample(range(10),3)={random.sample(range(10), 3)}")
    nums = [1, 2, 3, 4, 5]
    random.shuffle(nums)
    logging.info(f"shuffle([1..5]) -> {nums}")
    logging.info(f"6 位验证码: {gen_verify_code()}")


# ============================================================
# datetime：计算年龄、时区
# ============================================================
def calc_age(birth: dt.date) -> int:
    today = dt.date.today()
    age = today.year - birth.year
    if (today.month, today.day) < (birth.month, birth.day):
        age -= 1  # 生日还没到
    return age


def demo_datetime() -> None:
    logging.info("== datetime ==")
    now = dt.datetime.now()
    logging.info(f"现在: {now.strftime('%Y-%m-%d %H:%M:%S')}")
    # strptime：字符串解析
    parsed = dt.datetime.strptime("2024-12-25", "%Y-%m-%d")
    logging.info(f"strptime 解析: {parsed.date()}")
    # timedelta：时间差
    logging.info(f"100 天后: {(now + dt.timedelta(days=100)).date()}")
    birth = dt.date(2000, 5, 1)
    logging.info(f"出生 {birth} 的人今年 {calc_age(birth)} 岁")
    # timezone：时区
    tz_bj = dt.timezone(dt.timedelta(hours=8))
    logging.info(f"北京时间(带时区): {dt.datetime.now(tz_bj).strftime('%H:%M %Z')}")


# ============================================================
# re：提取邮箱和手机号
# ============================================================
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE_RE = re.compile(r"1[3-9]\d{9}")


def extract_contacts(text: str) -> Tuple[List[str], List[str]]:
    """从文本中提取邮箱和手机号。"""
    return EMAIL_RE.findall(text), PHONE_RE.findall(text)


def demo_re() -> None:
    logging.info("== re ==")
    text = "联系我: alice@example.com 或 13812345678，备用 bob@x.cn 13900001111"
    emails, phones = extract_contacts(text)
    logging.info(f"提取邮箱: {emails}")
    logging.info(f"提取手机: {phones}")
    # sub：替换（脱敏）
    logging.info(f"手机号脱敏: {PHONE_RE.sub('***********', text)}")
    # split：按多种分隔符切分
    logging.info(f"split: {re.split(r'[,，；;]+', 'a,b；c；d,e')}")
    # 分组捕获
    m = re.match(r"(\w+)-(\d+)", "order-2024")
    if m:
        logging.info(f"分组捕获: {m.group(1)} / {m.group(2)}")


# ============================================================
# collections：Counter 词频 / defaultdict / deque / namedtuple
# ============================================================
def word_freq(text: str) -> collections.Counter:
    return collections.Counter(text.split())


def demo_collections() -> None:
    logging.info("== collections ==")
    text = "the cat sat on the mat the cat"
    freq = word_freq(text)
    logging.info(f"词频: {dict(freq)}, 最常见 2: {freq.most_common(2)}")

    # defaultdict：缺失键自动创建默认值
    dd: dict[str, list[int]] = collections.defaultdict(list)
    for name, score in [("Alice", 90), ("Alice", 85), ("Bob", 70)]:
        dd[name].append(score)
    logging.info(f"defaultdict: {dict(dd)}")

    # deque：双端队列，头尾都 O(1)
    dq = collections.deque([1, 2, 3], maxlen=5)
    dq.appendleft(0)
    dq.append(4)
    logging.info(f"deque: {list(dq)}")

    # namedtuple：带字段名的元组，轻量级"类"
    Point = collections.namedtuple("Point", ["x", "y"])
    pt = Point(3, 4)
    logging.info(f"namedtuple: {pt}, x={pt.x}, 距原点={math.hypot(pt.x, pt.y):.2f}")


# ============================================================
# itertools / functools
# ============================================================
def demo_itertools_functools() -> None:
    logging.info("== itertools / functools ==")
    # itertools
    logging.info(f"chain: {list(itertools.chain([1, 2], [3, 4]))}")
    logging.info(f"islice: {list(itertools.islice(range(100), 3))}")
    logging.info(f"combinations: {list(itertools.combinations('ABC', 2))}")
    # groupby：按连续相同 key 分组（需先排序）
    for key, grp in itertools.groupby(sorted("aabbbc"), key=lambda c: c):
        logging.info(f"  groupby '{key}': {list(grp)}")

    # functools.lru_cache
    @functools.lru_cache(maxsize=None)
    def fib(n: int) -> int:
        return n if n < 2 else fib(n - 1) + fib(n - 2)
    logging.info(f"lru_cache fib(30)={fib(30)}, 缓存={fib.cache_info()}")

    # functools.partial
    def power(base: int, exp: int) -> int:
        return base ** exp
    square = functools.partial(power, exp=2)
    logging.info(f"partial square(5)={square(5)}")


# ============================================================
# typing：类型注解
# ============================================================
def demo_typing() -> None:
    logging.info("== typing ==")
    T = TypeVar("T")

    def first_or_none(items: List[T]) -> Optional[T]:
        """Optional[T] 等价于 Union[T, None]。"""
        return items[0] if items else None

    def double(x: Union[int, str]) -> Any:
        """Union 表示多种可能类型；Any 表示任意类型。"""
        return x * 2

    def apply(fn: Callable[[int], int], x: int) -> int:
        """Callable[参数, 返回]。"""
        return fn(x)

    pair: Tuple[int, str] = (1, "hello")
    scores: Dict[str, int] = {"Alice": 90}

    logging.info(f"first_or_none([])={first_or_none([])}, first_or_none([7])={first_or_none([7])}")
    logging.info(f"Union: double(3)={double(3)}, double('ab')={double('ab')}")
    logging.info(f"Callable: apply(lambda x:x*2, 5)={apply(lambda x: x * 2, 5)}")
    logging.info(f"Tuple={pair}, Dict={scores}")


# ============================================================
# json + tempfile：保存结果到临时文件
# ============================================================
def save_json_tmp(data: Any) -> Path:
    """把数据写入临时 JSON 文件，返回路径。"""
    # delete=False 让我们能再次打开它读取（默认 True 会在关闭时删除）
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", suffix=".json", prefix="result_", delete=False
    ) as f:
        json.dump(data, f, ensure_ascii=False, indent=2)  # ensure_ascii=False 保留中文
        return Path(f.name)


def demo_json_tempfile() -> None:
    logging.info("== json + tempfile ==")
    data = {
        "用户": "张三",
        "邮箱": "zhangsan@example.com",
        "验证码": gen_verify_code(),
        "时间": dt.datetime.now().isoformat(),
    }
    # dumps / loads：字符串 <-> 对象
    s = json.dumps(data, ensure_ascii=False)
    back = json.loads(s)
    logging.info(f"dumps+loads 往返，用户名: {back['用户']}（中文正常保留）")

    # dump / load：文件 <-> 对象
    path = save_json_tmp(data)
    logging.info(f"已保存到临时文件: {path.name}")
    with path.open(encoding="utf-8") as f:
        loaded = json.load(f)
    logging.info(f"读回验证码: {loaded['验证码']}")
    path.unlink()  # 用完手动清理
    logging.info("已删除临时文件")


# ============================================================
# shutil：copy / copytree / rmtree
# ============================================================
def demo_shutil() -> None:
    logging.info("== shutil ==")
    tmpdir = Path(tempfile.mkdtemp(prefix="shutil_demo_"))
    try:
        src = tmpdir / "a.txt"
        src.write_text("hello shutil", encoding="utf-8")
        dst = tmpdir / "b.txt"
        shutil.copy(src, dst)  # 复制文件
        logging.info(f"copy 文件内容: {dst.read_text(encoding='utf-8')!r}")

        sub = tmpdir / "sub"
        sub.mkdir()
        (sub / "c.txt").write_text("nested", encoding="utf-8")
        copy_dir = tmpdir / "sub_copy"
        shutil.copytree(sub, copy_dir)  # 递归复制目录
        logging.info(f"copytree 后文件数: {len(list(copy_dir.iterdir()))}")
    finally:
        shutil.rmtree(tmpdir)  # 递归删除整个目录
    logging.info(f"已清理临时目录，是否还存在: {tmpdir.exists()}")


# ============================================================
# argparse：命令行参数解析
# ============================================================
def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="课程 09 标准库小工具集")
    p.add_argument("--name", default="同学", help="打招呼的对象（默认：同学）")
    p.add_argument("--code-len", type=int, default=6, help="验证码长度（默认：6）")
    p.add_argument("--verbose", "-v", action="store_true", help="输出 DEBUG 级日志")
    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    setup_logging(args.verbose)

    logging.info(f"👋 你好，{args.name}！本 demo 演示常用标准库。")

    demo_os_sys_pathlib()
    demo_math()
    demo_random()
    demo_datetime()
    demo_re()
    demo_collections()
    demo_itertools_functools()
    demo_typing()
    demo_json_tempfile()
    demo_shutil()

    logging.info(f"你的 {args.code_len} 位专属验证码: {gen_verify_code(args.code_len)}")
    logging.info("✅ demo 运行完成。接下来请打开 exercises.py 完成练习。")


if __name__ == "__main__":
    main()
