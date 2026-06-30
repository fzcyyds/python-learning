"""课程 07 · 文件与异常 练习

完成下面的 TODO，然后用 uv run 验证：
    uv run exercises.py

每个函数都有 assert 自动验证，未完成会给出友好提示。
本练习会在系统临时目录创建文件用于测试，不会污染项目。
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path

# Windows 控制台默认 GBK，强制 UTF-8 避免中文/emoji 报错
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# =====================================================================
# 练习 1：统计文件行数与单词数
# =====================================================================
def count_lines_and_words(path: Path) -> tuple[int, int]:
    """统计文本文件的行数和单词数，返回 (行数, 单词数)。

    要求：
    - 用 with open + encoding="utf-8" 安全读取
    - 逐行迭代（不要 readlines 一次性加载大文件）
    - 单词按空白分割，空行算 0 个单词
    - 文件不存在时抛 FileNotFoundError（不要自己捕获）
    """
    lines = 0
    words = 0
    # TODO 1：在下方实现统计逻辑
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return lines, words


# =====================================================================
# 练习 2：安全的配置读取函数
# =====================================================================
class ConfigError(Exception):
    """配置错误基类。"""


class ConfigFileNotFoundError(ConfigError):
    """配置文件不存在。"""


class ConfigFormatError(ConfigError):
    """配置文件格式错误（不是合法 JSON 或缺少必需字段）。"""


def load_config(path: Path, required_keys: list[str]) -> dict:
    """安全读取 JSON 配置文件。

    要求：
    - 文件不存在 -> 抛 ConfigFileNotFoundError
    - JSON 解析失败 -> 抛 ConfigFormatError（用 raise from 保留原始 JSONDecodeError）
    - 缺少 required_keys 中任一键 -> 抛 ConfigFormatError
    - 成功 -> 返回解析后的 dict
    """
    # TODO 2：在下方实现
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return {}


# =====================================================================
# 练习 3：自定义 InvalidScoreError 并使用
# =====================================================================
class InvalidScoreError(ValueError):
    """分数非法（0~100 之外）。

    要求：
    - 继承 ValueError
    - __init__(self, score: int, message: str = "分数必须在 0~100")
    - 把 score 存为实例属性 self.score
    - 调用 super().__init__ 传入格式化后的消息
    """

    # TODO 3.1：实现 __init__
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    pass


def grade_students(scores: list[int]) -> dict[str, list[int]]:
    """按区间给分数分组，非法分数抛 InvalidScoreError。

    规则：
    - 90~100 优秀（excellent）
    - 75~89  良好（good）
    - 60~74  及格（pass）
    - 0~59   不及格（fail）
    - <0 或 >100 -> raise InvalidScoreError(score)

    返回：{"excellent": [...], "good": [...], "pass": [...], "fail": [...]}
    """
    result: dict[str, list[int]] = {
        "excellent": [], "good": [], "pass": [], "fail": [],
    }
    # TODO 3.2：在下方实现分组逻辑
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    return result


# =====================================================================
# 练习 4：用 contextmanager 实现目录切换
# =====================================================================
@contextmanager
def cd(path: Path):
    """临时切换工作目录，离开 with 块后恢复原目录。

    要求：
    - 进入时记录当前目录，os.chdir 到 path
    - yield（with 块内代码在此执行）
    - 无论是否异常，finally 中恢复到原目录
    - 这样可以保证即使 with 块抛异常，工作目录也能恢复

    用法：
        with cd(some_dir):
            # 此时 cwd 已切换
            ...
        # 此时 cwd 已恢复
    """
    # TODO 4：在下方实现
    # ===== 在下方写代码 =====

    # ===== 结束 =====
    pass


# =====================================================================
# 验证逻辑
# =====================================================================
def _make_tmp_file(content: str) -> Path:
    """创建临时文本文件，返回路径。"""
    fd, name = tempfile.mkstemp(suffix=".txt", prefix="ex07_")
    path = Path(name)
    try:
        os.write(fd, content.encode("utf-8"))
    finally:
        os.close(fd)
    return path


def check_exercise_1() -> bool:
    """检查练习 1。"""
    content = "hello world\nthis is line two\n\nlast line here\n"
    p = _make_tmp_file(content)
    try:
        lines, words = count_lines_and_words(p)
        # 4 行（含空行），单词数：2+4+0+3=9
        if lines != 4 or words != 9:
            print(f"    期望 (4, 9)，得到 ({lines}, {words})")
            return False
        # 不存在的文件应抛 FileNotFoundError
        try:
            count_lines_and_words(Path("__not_exist__.xyz"))
            return False
        except FileNotFoundError:
            pass
        return True
    finally:
        p.unlink(missing_ok=True)


def check_exercise_2() -> bool:
    """检查练习 2。"""
    # 正常情况
    cfg = _make_tmp_file('{"host": "localhost", "port": 8080}')
    try:
        result = load_config(cfg, ["host", "port"])
        if result != {"host": "localhost", "port": 8080}:
            print(f"    正常读取结果错误：{result}")
            return False
    finally:
        cfg.unlink(missing_ok=True)

    # 文件不存在
    try:
        load_config(Path("__no_such_file__.json"), ["host"])
        return False
    except ConfigFileNotFoundError:
        pass

    # JSON 格式错误
    bad = _make_tmp_file("{不是合法 json")
    try:
        try:
            load_config(bad, ["host"])
            return False
        except ConfigFormatError as e:
            # 应该有原始异常链
            if e.__cause__ is None:
                print("    ConfigFormatError 缺少异常链 __cause__")
                return False
    finally:
        bad.unlink(missing_ok=True)

    # 缺少必需字段
    missing = _make_tmp_file('{"host": "localhost"}')
    try:
        try:
            load_config(missing, ["host", "port"])
            return False
        except ConfigFormatError:
            pass
    finally:
        missing.unlink(missing_ok=True)
    return True


def check_exercise_3() -> bool:
    """检查练习 3。"""
    # 非法分数
    try:
        grade_students([50, 150])
        return False
    except InvalidScoreError as e:
        if e.score != 150:
            print(f"    e.score 应为 150，得到 {e.score}")
            return False
        if "150" not in str(e):
            print(f"    异常消息应包含 150：{e}")
            return False

    # 分组
    result = grade_students([95, 80, 65, 40, 100, 0, 75, 60])
    expected = {
        "excellent": [95, 100],
        "good": [80, 75],
        "pass": [65, 60],
        "fail": [40, 0],
    }
    if result != expected:
        print(f"    分组错误，期望 {expected}，得到 {result}")
        return False

    # 边界：负数
    try:
        grade_students([-1])
        return False
    except InvalidScoreError:
        pass
    # InvalidScoreError 应是 ValueError 子类
    if not issubclass(InvalidScoreError, ValueError):
        return False
    return True


def check_exercise_4() -> bool:
    """检查练习 4。"""
    original = Path.cwd()
    tmpdir = Path(tempfile.mkdtemp(prefix="ex07_cd_"))
    try:
        with cd(tmpdir):
            # 块内 cwd 应已切换
            if Path.cwd().resolve() != tmpdir.resolve():
                print(f"    块内 cwd 错误：{Path.cwd()} != {tmpdir}")
                return False
        # 正常退出后应恢复
        if Path.cwd().resolve() != original.resolve():
            print(f"    退出后 cwd 未恢复：{Path.cwd()} != {original}")
            return False

        # 异常情况下也应恢复
        try:
            with cd(tmpdir):
                raise RuntimeError("模拟出错")
        except RuntimeError:
            pass
        if Path.cwd().resolve() != original.resolve():
            print(f"    异常退出后 cwd 未恢复：{Path.cwd()} != {original}")
            return False
        return True
    finally:
        import shutil
        shutil.rmtree(tmpdir, ignore_errors=True)


def main() -> None:
    results = [
        ("练习 1：统计文件行数与单词数", check_exercise_1),
        ("练习 2：安全配置读取函数", check_exercise_2),
        ("练习 3：自定义 InvalidScoreError", check_exercise_3),
        ("练习 4：contextmanager 目录切换", check_exercise_4),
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
