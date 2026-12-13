#!/usr/bin/env python3
"""geo-ecology 典型链条组合脚本骨架（纯标准库 + NumPy，无真实文件读写）。"""

from __future__ import annotations

import argparse
import numpy as np


def fetch_forest_stub(data: np.ndarray) -> np.ndarray:
    """桩：真实工具调用待接入 — gfw-client（在途/提名，未完成）读取合成森林覆盖。"""
    return data * 1.0

def fetch_soil_stub(data: np.ndarray) -> np.ndarray:
    """桩：真实工具调用待接入 — soil-client（在途/提名，未完成）读取合成土壤图层。"""
    return data * 1.0

def compute_metrics_stub(data: np.ndarray) -> np.ndarray:
    """桩：真实工具调用待接入 — geograph/pylandstats（在途/提名，未完成）计算景观格局指数。"""
    return data * 1.0

def run_chain(dry_run: bool = True) -> list[tuple[str, str, str]]:
    """执行合成骨架链条并返回步骤记录。"""
    rng = np.random.default_rng(42)
    arr = rng.random((4, 4), dtype=np.float64)
    steps: list[tuple[str, str, str]] = []
    steps.append(("1", "fetch_forest_stub", "gfw-client（在途/提名，未完成）读取合成森林覆盖"))
    arr = fetch_forest_stub(arr)
    steps.append(("2", "fetch_soil_stub", "soil-client（在途/提名，未完成）读取合成土壤图层"))
    arr = fetch_soil_stub(arr)
    steps.append(("3", "compute_metrics_stub", "geograph/pylandstats（在途/提名，未完成）计算景观格局指数"))
    arr = compute_metrics_stub(arr)
    if dry_run:
        print(f"[DRY-RUN] geo-ecology chain ({len(steps)} steps, synthetic array shape={arr.shape}, mean={arr.mean():.4f}):")
        for idx, fn_name, desc in steps:
            print(f"  Step {idx}: {fn_name} -> {desc}")
    return steps


def main() -> int:
    parser = argparse.ArgumentParser(description="geo-ecology chain skeleton script")
    parser.add_argument("--dry-run", action="store_true", help="Print chain steps without real I/O")
    args = parser.parse_args()
    run_chain(dry_run=args.dry_run or True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
