"""课程 10 · 第三方库实践 示例代码

运行方式（确保在 10-third-party 目录下，且已执行过 uv add）：
    uv run demo.py

本脚本演示 requests / numpy / pandas / matplotlib 四个库的常见用法。
- requests 部分用 try/except 包裹，无网络时打印提示并跳过，不会让程序崩溃。
- numpy / pandas / matplotlib 完全离线可运行。
- matplotlib 使用 Agg 后端，把图片保存到 output.png，不弹窗。
"""
from __future__ import annotations

import sys
import time

# Windows 控制台默认 GBK，遇到 emoji/中文会 UnicodeEncodeError
# 强制 stdout/stderr 用 UTF-8，是跨平台脚本的标准做法
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


# ============================================================
# 一、requests：HTTP 客户端（联网部分，无网络自动跳过）
# ============================================================
def demo_requests() -> None:
    print("=" * 60)
    print("一、requests：HTTP 客户端")
    print("=" * 60)

    try:
        import requests  # 延迟导入：未装依赖时给出清晰提示
    except ImportError:
        print("  [跳过] 未安装 requests，请先执行: uv add requests")
        return

    # --- GET 请求：带参数、headers、超时 ---
    try:
        print("\n[1] GET https://httpbin.org/get")
        resp = requests.get(
            "https://httpbin.org/get",
            params={"course": "python", "no": 10},
            headers={"User-Agent": "third-party-demo/1.0"},
            timeout=5,
        )
        resp.raise_for_status()  # 4xx/5xx 抛 HTTPError
        print(f"  状态码   : {resp.status_code}")
        print(f"  响应耗时 : {resp.elapsed.total_seconds():.3f}s")
        data = resp.json()
        # httpbin 会把请求参数回显在 args 字段
        print(f"  回显参数 : {data.get('args')}")
        print(f"  来源 IP  : {data.get('origin')}")
    except requests.exceptions.Timeout:
        print("  [跳过] 请求超时（无网络或 httpbin 不可达），继续演示后续内容。")
    except requests.exceptions.ConnectionError:
        print("  [跳过] 连接失败（无网络），继续演示后续内容。")
    except requests.exceptions.RequestException as e:
        print(f"  [跳过] 请求异常: {e}")

    # --- POST 请求：发送 JSON ---
    try:
        print("\n[2] POST https://httpbin.org/post  (发送 JSON)")
        r = requests.post(
            "https://httpbin.org/post",
            json={"name": "Ada", "age": 30},
            timeout=5,
        )
        r.raise_for_status()
        echoed = r.json().get("json")
        print(f"  服务端回显的 JSON: {echoed}")
    except requests.exceptions.RequestException as e:
        print(f"  [跳过] POST 异常（可能是无网络）: {e}")

    # --- Session 复用连接 ---
    try:
        print("\n[3] Session 复用连接，连续发两次 GET")
        with requests.Session() as s:
            s.headers.update({"User-Agent": "session-demo/1.0"})
            t0 = time.perf_counter()
            r1 = s.get("https://httpbin.org/get", timeout=5)
            r2 = s.get("https://httpbin.org/get", timeout=5)
            dt = time.perf_counter() - t0
            print(f"  两次请求总耗时: {dt:.3f}s (Session 复用底层连接)")
            print(f"  两次状态码    : {r1.status_code}, {r2.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"  [跳过] Session 演示异常（可能是无网络）: {e}")

    print("\n  小结：requests 用 timeout + raise_for_status + try/except 三件套保证健壮性。")


# ============================================================
# 二、numpy：数值计算（完全离线）
# ============================================================
def demo_numpy() -> None:
    print("\n" + "=" * 60)
    print("二、numpy：数值计算")
    print("=" * 60)

    import numpy as np

    # --- ndarray 创建 ---
    print("\n[1] ndarray 创建")
    a = np.array([1, 2, 3, 4, 5])
    b = np.arange(12).reshape(3, 4)        # 0~11 摆成 3x4
    c = np.zeros((2, 3), dtype=int)
    d = np.linspace(0, 1, 5)               # 0~1 均匀取 5 个点
    print(f"  a = {a}")
    print(f"  b =\n{b}")
    print(f"  b.shape={b.shape}  b.ndim={b.ndim}  b.dtype={b.dtype}")
    print(f"  c =\n{c}")
    print(f"  d = {d}")

    # --- 形状 / 索引 / 切片 ---
    print("\n[2] 索引与切片")
    print(f"  b[0]      = {b[0]}        # 第 0 行")
    print(f"  b[:, 1]   = {b[:, 1]}     # 第 1 列")
    print(f"  b[1:, 2:] =\n{b[1:, 2:]}  # 子块")
    print(f"  b[b > 5]  = {b[b > 5]}    # 布尔索引")

    # --- 广播：不同形状按规则扩展 ---
    print("\n[3] 广播 broadcast")
    col = np.array([[1], [2], [3]])        # shape (3, 1)
    row = np.array([10, 20, 30, 40])       # shape (4,)
    print(f"  col.shape={col.shape}, row.shape={row.shape}")
    print(f"  col + row =\n{col + row}     # 广播成 (3, 4)")

    # --- 向量化运算 vs list 性能对比 ---
    print("\n[4] 向量化 vs 原生 list 性能")
    n = 1_000_000
    lst_a = list(range(n))
    lst_b = list(range(n))

    t0 = time.perf_counter()
    lst_sum = [x + y for x, y in zip(lst_a, lst_b)]
    t_list = time.perf_counter() - t0

    arr_a = np.arange(n)
    arr_b = np.arange(n)
    t0 = time.perf_counter()
    arr_sum = arr_a + arr_b
    t_np = time.perf_counter() - t0

    print(f"  list 逐元素相加 ({n:,} 项): {t_list*1000:.2f} ms")
    print(f"  numpy 向量相加   ({n:,} 项): {t_np*1000:.2f} ms")
    print(f"  加速比: {t_list / max(t_np, 1e-9):.1f}x")
    print(f"  结果一致: {lst_sum[:3] == arr_sum[:3].tolist()}")

    print("\n  小结：numpy 用连续内存 + C 实现，向量化运算比纯 Python 快 10~100 倍。")


# ============================================================
# 三、pandas：表格分析（完全离线）
# ============================================================
def demo_pandas() -> None:
    print("\n" + "=" * 60)
    print("三、pandas：表格分析")
    print("=" * 60)

    import pandas as pd

    # --- Series / DataFrame 创建 ---
    print("\n[1] Series 与 DataFrame 创建")
    s = pd.Series([90, 85, 78, 92], name="score", index=["A", "B", "C", "D"])
    print(f"  Series:\n{s}")

    df = pd.DataFrame(
        {
            "name": ["小明", "小红", "小刚", "小美", "小强"],
            "class": ["A", "A", "B", "B", "A"],
            "math": [90, 85, 78, 92, 88],
            "english": [82, 91, 75, 88, 95],
        }
    )
    print(f"\n  DataFrame:\n{df}")
    print(f"\n  df.shape={df.shape}  df.columns={list(df.columns)}")
    print(f"  df.dtypes:\n{df.dtypes}")

    # --- 读写 CSV（用 StringIO 演示，不依赖磁盘文件）---
    print("\n[2] 读写 CSV")
    from io import StringIO

    csv_text = "name,class,score\n小明,A,90\n小红,A,85\n小刚,B,78\n"
    df_csv = pd.read_csv(StringIO(csv_text))
    print(f"  从 CSV 读入:\n{df_csv}")

    buf = StringIO()
    df_csv.to_csv(buf, index=False)
    print(f"  写回 CSV:\n{buf.getvalue().strip()}")

    # --- 筛选 ---
    print("\n[3] 筛选")
    high = df[df["math"] >= 88]
    print(f"  math >= 88 的行:\n{high}")
    multi = df[(df["class"] == "A") & (df["english"] > 85)]
    print(f"\n  A 班且 english>85:\n{multi}")

    # --- 排序 ---
    print("\n[4] 排序")
    sorted_df = df.sort_values("math", ascending=False)
    print(f"  按 math 降序:\n{sorted_df}")

    # --- 分组聚合 groupby ---
    print("\n[5] 分组聚合 groupby")
    grouped = df.groupby("class")[["math", "english"]].mean()
    print(f"  各班 math/english 平均:\n{grouped}")
    agg = df.groupby("class")["math"].agg(["mean", "max", "min", "count"])
    print(f"\n  math 的 mean/max/min/count:\n{agg}")

    # --- 新增列 / apply ---
    print("\n[6] 新增派生列")
    df["total"] = df["math"] + df["english"]
    df["avg"] = df[["math", "english"]].mean(axis=1)
    print(f"  加上 total 和 avg:\n{df[['name', 'class', 'total', 'avg']]}")

    print("\n  小结：pandas 把 SQL 的 select/where/group by/order by 搬进了 Python。")


# ============================================================
# 四、matplotlib：可视化（Agg 后端，保存到 output.png）
# ============================================================
def demo_matplotlib() -> None:
    print("\n" + "=" * 60)
    print("四、matplotlib：可视化（Agg 后端 → output.png）")
    print("=" * 60)

    # 必须在 import pyplot 之前切到 Agg，否则无 GUI 环境会报错
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    import numpy as np

    # 配置中文字体：Windows 自带 SimHei / Microsoft YaHei，避免中文显示成方框
    for cand in ["Microsoft YaHei", "SimHei", "SimSun", "DejaVu Sans"]:
        try:
            font_manager.findfont(cand, fallback_to_default=False)
            plt.rcParams["font.sans-serif"] = [cand]
            plt.rcParams["axes.unicode_minus"] = False  # 负号正常显示
            break
        except Exception:
            continue

    fig, axes = plt.subplots(1, 3, figsize=(15, 4))

    # --- 折线图 ---
    x = np.linspace(0, 2 * np.pi, 100)
    axes[0].plot(x, np.sin(x), label="sin", color="tab:blue")
    axes[0].plot(x, np.cos(x), label="cos", color="tab:orange")
    axes[0].set_title("折线图: sin & cos")
    axes[0].set_xlabel("x")
    axes[0].set_ylabel("y")
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)

    # --- 柱状图 ---
    classes = ["A", "B", "C"]
    means = [88, 82, 90]
    axes[1].bar(classes, means, color=["#4C72B0", "#55A868", "#C44E52"])
    axes[1].set_title("柱状图: 各班平均分")
    axes[1].set_ylabel("平均分")
    for i, v in enumerate(means):
        axes[1].text(i, v + 0.5, str(v), ha="center")

    # --- 散点图 ---
    rng = np.random.default_rng(42)
    xs = rng.normal(50, 10, 50)
    ys = xs * 0.6 + rng.normal(0, 4, 50)
    axes[2].scatter(xs, ys, alpha=0.7, color="tab:green")
    axes[2].set_title("散点图: 学习时长 vs 分数")
    axes[2].set_xlabel("学习时长(h)")
    axes[2].set_ylabel("分数")

    plt.tight_layout()
    out = "output.png"
    plt.savefig(out, dpi=120)
    plt.close(fig)
    print(f"  已保存三合一图到: {out}")
    print("  - 子图1: sin/cos 折线")
    print("  - 子图2: 各班平均分柱状")
    print("  - 子图3: 散点图")
    print("\n  小结：matplotlib.use('Agg') 让脚本在无显示器的服务器上也能出图。")


def main() -> None:
    demo_requests()
    demo_numpy()
    demo_pandas()
    demo_matplotlib()
    print("\n✅ demo 运行完成。打开 output.png 看图，然后做 exercises.py。")


if __name__ == "__main__":
    main()
