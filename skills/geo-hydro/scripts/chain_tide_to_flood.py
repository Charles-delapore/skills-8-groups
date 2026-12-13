#!/usr/bin/env python3
"""geo-hydro 典型链条组合脚本骨架（纯标准库 + NumPy，无真实文件读写）。"""

from __future__ import annotations

import argparse
import numpy as np


def fetch_tide_stub(data: np.ndarray) -> np.ndarray:
    """桩：真实工具调用待接入 — tide-client 获取合成潮位序列。"""
    return data * 1.0

def calc_eflow_stub(data: np.ndarray) -> np.ndarray:
    """桩：真实工具调用待接入 — eflowcalc-ng（在途/提名，未完成）计算流量指标。"""
    return data * 1.0

def run_runoff_stub(data: np.ndarray) -> np.ndarray:
    """桩：真实工具调用待接入 — pytopkapi-ng（在途/提名，未完成）产汇流模拟。"""
    return data * 1.0

def run_chain(dry_run: bool = True) -> list[tuple[str, str, str]]:
    """执行合成骨架链条并返回步骤记录。"""
    rng = np.random.default_rng(42)
    arr = rng.random((4, 4), dtype=np.float64)
    steps: list[tuple[str, str, str]] = []
    steps.append(("1", "fetch_tide_stub", "tide-client 获取合成潮位序列"))
    arr = fetch_tide_stub(arr)
    steps.append(("2", "calc_eflow_stub", "eflowcalc-ng（在途/提名，未完成）计算流量指标"))
    arr = calc_eflow_stub(arr)
    steps.append(("3", "run_runoff_stub", "pytopkapi-ng（在途/提名，未完成）产汇流模拟"))
    arr = run_runoff_stub(arr)
    if dry_run:
        print(f"[DRY-RUN] geo-hydro chain ({len(steps)} steps, synthetic array shape={arr.shape}, mean={arr.mean():.4f}):")
        for idx, fn_name, desc in steps:
            print(f"  Step {idx}: {fn_name} -> {desc}")
    return steps


def main() -> int:
    parser = argparse.ArgumentParser(description="geo-hydro chain skeleton script")
    parser.add_argument("--dry-run", action="store_true", help="Print chain steps without real I/O")
    args = parser.parse_args()
    run_chain(dry_run=args.dry_run or True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
