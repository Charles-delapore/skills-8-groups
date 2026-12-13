#!/usr/bin/env python3
"""geo-terrain 典型链条组合脚本骨架（纯标准库 + NumPy，无真实文件读写）。"""

from __future__ import annotations

import argparse
import numpy as np


def fetch_elevation_stub(data: np.ndarray) -> np.ndarray:
    """桩：真实工具调用待接入 — srtm-ng 取合成高程网格。"""
    return data * 1.0

def fill_depressions_stub(data: np.ndarray) -> np.ndarray:
    """桩：真实工具调用待接入 — demfill-py（在途/提名，未完成）填洼处理。"""
    return data * 1.0

def compute_ls_stub(data: np.ndarray) -> np.ndarray:
    """桩：真实工具调用待接入 — 计算坡度与 LS 因子（合成演示）。"""
    return data * 1.0

def estimate_erosion_stub(data: np.ndarray) -> np.ndarray:
    """桩：真实工具调用待接入 — pyrusle-xarray（在途/提名，未完成）侵蚀估算。"""
    return data * 1.0

def run_chain(dry_run: bool = True) -> list[tuple[str, str, str]]:
    """执行合成骨架链条并返回步骤记录。"""
    rng = np.random.default_rng(42)
    arr = rng.random((4, 4), dtype=np.float64)
    steps: list[tuple[str, str, str]] = []
    steps.append(("1", "fetch_elevation_stub", "srtm-ng 取合成高程网格"))
    arr = fetch_elevation_stub(arr)
    steps.append(("2", "fill_depressions_stub", "demfill-py（在途/提名，未完成）填洼处理"))
    arr = fill_depressions_stub(arr)
    steps.append(("3", "compute_ls_stub", "计算坡度与 LS 因子（合成演示）"))
    arr = compute_ls_stub(arr)
    steps.append(("4", "estimate_erosion_stub", "pyrusle-xarray（在途/提名，未完成）侵蚀估算"))
    arr = estimate_erosion_stub(arr)
    if dry_run:
        print(f"[DRY-RUN] geo-terrain chain ({len(steps)} steps, synthetic array shape={arr.shape}, mean={arr.mean():.4f}):")
        for idx, fn_name, desc in steps:
            print(f"  Step {idx}: {fn_name} -> {desc}")
    return steps


def main() -> int:
    parser = argparse.ArgumentParser(description="geo-terrain chain skeleton script")
    parser.add_argument("--dry-run", action="store_true", help="Print chain steps without real I/O")
    args = parser.parse_args()
    run_chain(dry_run=args.dry_run or True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
