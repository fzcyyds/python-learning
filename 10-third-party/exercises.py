"""课程 10 · 第三方库实践 练习

完成下面的 4 个 TODO，然后用 uv run 验证：
    uv run exercises.py

依赖（若未安装请先在课程目录执行）：
    uv add requests numpy pandas matplotlib

设计目标：
    1. numpy 矩阵乘法
    2. pandas 学生成绩统计
    3. matplotlib 画正弦曲线并保存
    4. 带异常处理 + 超时的 HTTP 客户端函数
"""
from __future__ import annotations

import sys

# Windows 控制台默认 GBK，强制 UTF-8 避免中文/emoji 报错
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# ============================================================
# 练习 1：用 numpy 实现矩阵乘法
# ============================================================
def exercise_1_matrix_multiply() -> None:
    """TODO 1：用 numpy 完成矩阵乘法并打印结果。

    要求：
      - 用 np.array 创建矩阵 A (2x3) 和 B (3x2)，元素自定
      - 用 A @ B 或 np.dot 计算矩阵乘法
      - 打印 A、B、以及乘积结果 C
      - 用 assert 验证 C.shape == (2, 2)
    """
    import numpy as np

    # ===== 在下方写代码 =====

    # ===== 结束 =====
    # 取消下面注释并改成你的变量名以验证
    # assert C.shape == (2, 2), f"矩阵乘法结果形状应为 (2,2)，实际 {C.shape}"


# ============================================================
# 练习 2：用 pandas 统计学生成绩
# ============================================================
def exercise_2_score_stats() -> None:
    """TODO 2：用 pandas 统计学生成绩。

    给定 DataFrame（见下方 df），请完成：
      a) 计算全班的 math 平均分、english 平均分
      b) 找出 math 最高分的那个学生姓名
      c) 按 class 分组，计算每班每科的 mean 和 max
      d) 给每个学生加一列 'total' = math + english，并按 total 降序排序
    把结果都打印出来。
    """
    import pandas as pd

    df = pd.DataFrame(
        {
            "name": ["小明", "小红", "小刚", "小美", "小强", "小丽"],
            "class": ["A", "A", "B", "B", "A", "B"],
            "math": [90, 85, 78, 92, 88, 76],
            "english": [82, 91, 75, 88, 95, 80],
        }
    )

    # ===== 在下方写代码 =====

    # ===== 结束 =====


# ============================================================
# 练习 3：用 matplotlib 画正弦曲线并保存
# ============================================================
def exercise_3_plot_sine() -> None:
    """TODO 3：用 matplotlib 画正弦曲线并保存到 sine.png。

    要求：
      - 使用 Agg 后端：matplotlib.use("Agg")（在 import pyplot 之前）
      - 在 [0, 4*pi] 区间取 200 个点画 sin
      - 标题、x/y 轴标签、网格线齐全
      - 保存为 sine.png，dpi=100
      - 打印 "已保存 sine.png"
    """
    # ===== 在下方写代码 =====

    # ===== 结束 =====


# ============================================================
# 练习 4：带异常处理 + 超时的 HTTP 客户端函数
# ============================================================
def exercise_4_http_client() -> dict | str:
    """TODO 4：写一个健壮的 HTTP GET 函数并调用它。

    要求：
      - 函数签名：def get_json(url: str, timeout: float = 5.0) -> dict | str
      - 成功：返回响应的 JSON（dict）
      - 失败（超时 / 连接错误 / 状态码非 2xx）：返回描述错误的字符串
      - 用 https://httpbin.org/get 测试，无网络时返回错误字符串即可
    最后在本函数里调用 get_json 并返回结果。
    """
    import requests

    def get_json(url: str, timeout: float = 5.0) -> dict | str:
        # ===== 在下方写代码 =====

        # ===== 结束 =====
        return {}

    # 调用并返回结果（无网络会返回错误字符串，不会抛异常）
    return get_json("https://httpbin.org/get", timeout=5.0)


def main() -> None:
    print("== 练习 1：numpy 矩阵乘法 ==")
    exercise_1_matrix_multiply()

    print("\n== 练习 2：pandas 学生成绩统计 ==")
    exercise_2_score_stats()

    print("\n== 练习 3：matplotlib 正弦曲线 ==")
    exercise_3_plot_sine()

    print("\n== 练习 4：HTTP 客户端 ==")
    result = exercise_4_http_client()
    print(f"  结果: {result}")

    print("\n🎉 全部练习执行完毕（请检查上面是否有未完成的 TODO）。")


if __name__ == "__main__":
    main()
