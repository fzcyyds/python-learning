"""课程 09 · 常用标准库 练习

完成下面的 TODO，然后用 uv run 验证：
    uv run exercises.py

每个练习都用 assert 自动验证，未完成会给出友好提示。
"""
from __future__ import annotations

import sys

# Windows 控制台默认 GBK，强制 UTF-8 避免中文/emoji 报错
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

import collections
import datetime as dt
import re
from typing import List


# ============================================================
# 练习 1：命令行口令生成器
# ============================================================
def generate_password(length: int = 12, use_symbols: bool = True) -> str:
    """TODO 1：生成指定长度的随机口令。

    要求：
      - 包含大写字母、小写字母、数字
      - use_symbols 为 True 时额外包含 !@#$%^&*
      - 保证至少包含大写、小写、数字各一个（避免出现"全是某类"的退化情况）
      - 返回打乱后的口令字符串
    提示：可用 random.choice / random.shuffle，或 random.SystemRandom 更安全。
    """
    import random
    # TODO: 在此写代码
    pass


# ============================================================
# 练习 2：解析日志统计 IP
# ============================================================
def count_ips(log_lines: List[str]) -> collections.Counter:
    """TODO 2：从日志行中提取开头的 IP 并统计出现次数。

    日志格式示例: '192.168.1.1 - - [01/Jan/2024:12:00:00] GET /'
    返回 collections.Counter，key 是 IP，value 是出现次数。
    提示：用 re.match 提取行首的 IPv4 地址，再用 collections.Counter 统计。
    """
    # TODO: 在此写代码
    pass


# ============================================================
# 练习 3：用 re 校验身份证号
# ============================================================
ID_CARD_RE = re.compile(r"")  # TODO: 填写 18 位身份证正则


def is_valid_id_card(s: str) -> bool:
    """TODO 3：校验 18 位身份证号（简化版）。

    规则：18 位，前 17 位为数字，最后一位为数字或大写 X。
    返回 bool。
    提示：用 ID_CARD_RE.fullmatch(s) 判断。
    """
    # TODO: 用 ID_CARD_RE.fullmatch 实现
    pass


# ============================================================
# 练习 4：用 datetime 计算工作日
# ============================================================
def count_workdays(start: dt.date, end: dt.date) -> int:
    """TODO 4：计算两个日期之间的工作日天数（含 start，不含 end）。

    工作日 = 周一到周五。
    提示：
      - 用 dt.timedelta(days=1) 逐日推进
      - date.weekday() 返回 0(周一)~6(周日)
    """
    # TODO: 在此写代码
    pass


def main() -> None:
    print("== 练习 1：口令生成器 ==")
    pwd = generate_password(16, use_symbols=True)
    print(f"生成的口令: {pwd}")
    assert isinstance(pwd, str) and len(pwd) == 16, "应为 16 位字符串"
    assert any(c.islower() for c in pwd), "应含小写字母"
    assert any(c.isupper() for c in pwd), "应含大写字母"
    assert any(c.isdigit() for c in pwd), "应含数字"
    allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*")
    assert set(pwd).issubset(allowed), "包含非法字符"
    print("✓ 通过\n")

    print("== 练习 2：统计 IP ==")
    logs = [
        "192.168.1.1 - - [01/Jan/2024:12:00:00] GET /",
        "10.0.0.5 - - [01/Jan/2024:12:01:00] POST /login",
        "192.168.1.1 - - [01/Jan/2024:12:02:00] GET /api",
        "10.0.0.5 - - [01/Jan/2024:12:03:00] GET /",
        "172.16.0.3 - - [01/Jan/2024:12:04:00] GET /",
    ]
    ips = count_ips(logs)
    print(f"IP 统计: {dict(ips)}")
    assert ips["192.168.1.1"] == 2, "192.168.1.1 应出现 2 次"
    assert ips["10.0.0.5"] == 2, "10.0.0.5 应出现 2 次"
    assert ips["172.16.0.3"] == 1, "172.16.0.3 应出现 1 次"
    print("✓ 通过\n")

    print("== 练习 3：身份证校验 ==")
    assert is_valid_id_card("110101199003077334") is True, "合法身份证应通过"
    assert is_valid_id_card("11010119900307733X") is True, "末位 X 合法"
    assert is_valid_id_card("12345") is False, "位数不足"
    assert is_valid_id_card("11010119900307733a") is False, "末位非法字符"
    assert is_valid_id_card("1101011990030773349") is False, "位数过多"
    print("✓ 通过\n")

    print("== 练习 4：计算工作日 ==")
    start = dt.date(2024, 1, 1)   # 周一
    end = dt.date(2024, 1, 8)     # 下周一
    wd = count_workdays(start, end)
    print(f"{start} 到 {end} 的工作日: {wd} 天")
    assert wd == 5, "1月1日(周一)到1月8日(周一)之间工作日应为 5 天"
    # 跨周末再验一次
    assert count_workdays(dt.date(2024, 1, 5), dt.date(2024, 1, 8)) == 1, "周五到下周一只有周五 1 天"
    print("✓ 通过\n")

    print("🎉 全部练习完成！")


if __name__ == "__main__":
    main()
