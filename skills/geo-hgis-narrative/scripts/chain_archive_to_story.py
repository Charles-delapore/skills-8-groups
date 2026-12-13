#!/usr/bin/env python3
"""geo-hgis-narrative 典型链条组合脚本骨架（纯标准库 + NumPy，无真实文件读写）。"""

from __future__ import annotations

import argparse
import numpy as np


def extract_places_stub(data: np.ndarray) -> np.ndarray:
    """桩：真实工具调用待接入 — geotext-ng 从合成史料文本抽取地名。"""
    return data * 1.0

def align_histmap_stub(data: np.ndarray) -> np.ndarray:
    """桩：真实工具调用待接入 — histmap-align（在途/提名，未完成）古舆图控制点配准。"""
    return data * 1.0

def visualize_story_stub(data: np.ndarray) -> np.ndarray:
    """桩：真实工具调用待接入 — palladio-ng / geostory-py（在途/提名，未完成）构建叙事视图。"""
    return data * 1.0

def run_chain(dry_run: bool = True) -> list[tuple[str, str, str]]:
    """执行合成骨架链条并返回步骤记录。"""
    rng = np.random.default_rng(42)
    arr = rng.random((4, 4), dtype=np.float64)
    steps: list[tuple[str, str, str]] = []
    steps.append(("1", "extract_places_stub", "geotext-ng 从合成史料文本抽取地名"))
    arr = extract_places_stub(arr)
    steps.append(("2", "align_histmap_stub", "histmap-align（在途/提名，未完成）古舆图控制点配准"))
    arr = align_histmap_stub(arr)
    steps.append(("3", "visualize_story_stub", "palladio-ng / geostory-py（在途/提名，未完成）构建叙事视图"))
    arr = visualize_story_stub(arr)
    if dry_run:
        print(f"[DRY-RUN] geo-hgis-narrative chain ({len(steps)} steps, synthetic array shape={arr.shape}, mean={arr.mean():.4f}):")
        for idx, fn_name, desc in steps:
            print(f"  Step {idx}: {fn_name} -> {desc}")
    return steps


def main() -> int:
    parser = argparse.ArgumentParser(description="geo-hgis-narrative chain skeleton script")
    parser.add_argument("--dry-run", action="store_true", help="Print chain steps without real I/O")
    args = parser.parse_args()
    run_chain(dry_run=args.dry_run or True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
