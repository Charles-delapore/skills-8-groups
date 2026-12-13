#!/usr/bin/env python3
"""geo-mobility 典型链条组合脚本骨架（纯标准库 + NumPy，无真实文件读写）。"""

from __future__ import annotations

import argparse
import numpy as np


def load_gtfs_stub(data: np.ndarray) -> np.ndarray:
    """桩：真实工具调用待接入 — partridge-ng 读取合成 GTFS 站点与班次。"""
    return data * 1.0

def analyze_mobility_stub(data: np.ndarray) -> np.ndarray:
    """桩：真实工具调用待接入 — scikit-mobility-ng（在途/提名，未完成）出行矩阵汇总。"""
    return data * 1.0

def detect_communities_stub(data: np.ndarray) -> np.ndarray:
    """桩：真实工具调用待接入 — tau-ng 执行空间网络社区发现。"""
    return data * 1.0

def run_chain(dry_run: bool = True) -> list[tuple[str, str, str]]:
    """执行合成骨架链条并返回步骤记录。"""
    rng = np.random.default_rng(42)
    arr = rng.random((4, 4), dtype=np.float64)
    steps: list[tuple[str, str, str]] = []
    steps.append(("1", "load_gtfs_stub", "partridge-ng 读取合成 GTFS 站点与班次"))
    arr = load_gtfs_stub(arr)
    steps.append(("2", "analyze_mobility_stub", "scikit-mobility-ng（在途/提名，未完成）出行矩阵汇总"))
    arr = analyze_mobility_stub(arr)
    steps.append(("3", "detect_communities_stub", "tau-ng 执行空间网络社区发现"))
    arr = detect_communities_stub(arr)
    if dry_run:
        print(f"[DRY-RUN] geo-mobility chain ({len(steps)} steps, synthetic array shape={arr.shape}, mean={arr.mean():.4f}):")
        for idx, fn_name, desc in steps:
            print(f"  Step {idx}: {fn_name} -> {desc}")
    return steps


def main() -> int:
    parser = argparse.ArgumentParser(description="geo-mobility chain skeleton script")
    parser.add_argument("--dry-run", action="store_true", help="Print chain steps without real I/O")
    args = parser.parse_args()
    run_chain(dry_run=args.dry_run or True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
