"""Structural and compliance tests for geo-atlas-skills."""

import re
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"

EXPECTED_GROUPS = {
    "geo-terrain": {
        "script": "chain_dem_to_ls.py",
        "catalog_tools": {"srtm-ng", "geocoder-ng", "usaddress-ng", "ring-vector"},
    },
    "geo-hydro": {
        "script": "chain_tide_to_flood.py",
        "catalog_tools": {"tide-client"},
    },
    "geo-mobility": {
        "script": "chain_gtfs_to_access.py",
        "catalog_tools": {"tau-ng", "partridge-ng"},
    },
    "geo-socio-health": {
        "script": "chain_scan_to_cluster.py",
        "catalog_tools": {"moving-lisa"},
    },
    "geo-hgis-narrative": {
        "script": "chain_archive_to_story.py",
        "catalog_tools": {"palladio-ng", "geotext-ng"},
    },
    "geo-ecology": {
        "script": "chain_lulc_to_metrics.py",
        "catalog_tools": set(),
    },
    "geo-multimodal-fusion": {
        "script": "chain_raster_to_fusion.py",
        "catalog_tools": set(),
    },
    "geo-publish-qgis": {
        "script": "chain_result_to_publish.py",
        "catalog_tools": set(),
    },
}

APPENDIX_TOOLS = {
    "srtm-ng",
    "geocoder-ng",
    "usaddress-ng",
    "tau-ng",
    "palladio-ng",
    "partridge-ng",
    "geotext-ng",
    "ring-vector",
    "moving-lisa",
    "tide-client",
}

REQUIRED_SECTIONS = [
    "适用范围与格子",
    "决策树",
    "CRS 与坐标纪律",
    "典型链条",
    "避坑清单",
]

FORK_RULE = "大批量栅格处理、海量地址清洗、远程抓取任务走 context: fork 派子智能体执行，不得在主会话里跑"


def _parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, flags=re.DOTALL)
    if not match:
        raise AssertionError("SKILL.md missing YAML frontmatter delimited by ---")
    raw_fm, body = match.group(1), match.group(2)
    fm: dict[str, str] = {}
    for line in raw_fm.splitlines():
        if ":" in line and not line.startswith(" ") and not line.startswith("-"):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm, body


class TestSkillsStructure(unittest.TestCase):
    def test_all_8_directories_exist(self) -> None:
        actual = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
        self.assertEqual(actual, set(EXPECTED_GROUPS.keys()))

    def test_skill_md_frontmatter_and_sections(self) -> None:
        for group in EXPECTED_GROUPS:
            skill_md = SKILLS_DIR / group / "SKILL.md"
            self.assertTrue(skill_md.exists(), f"Missing {skill_md}")
            text = skill_md.read_text(encoding="utf-8")
            fm, body = _parse_frontmatter(text)

            self.assertEqual(fm.get("name"), group)
            self.assertEqual(fm.get("trust_level"), "VERIFIED")
            desc = fm.get("description", "")
            self.assertTrue(desc, f"{group}: empty description")
            token_count = len(desc.split())
            self.assertLessEqual(
                token_count,
                60,
                f"{group}: description has {token_count} whitespace tokens (>60)",
            )
            self.assertIn("triggers:", text)

            for sec in REQUIRED_SECTIONS:
                self.assertIn(sec, body, f"{group}: missing section '{sec}'")

            self.assertIn(FORK_RULE, body, f"{group}: missing required context: fork pitfall rule")

    def test_catalog_md_only_contains_appendix_tools(self) -> None:
        for group, meta in EXPECTED_GROUPS.items():
            catalog_md = SKILLS_DIR / group / "references" / "catalog.md"
            self.assertTrue(catalog_md.exists(), f"Missing {catalog_md}")
            text = catalog_md.read_text(encoding="utf-8")
            expected_tools = meta["catalog_tools"]

            if not expected_tools:
                self.assertIn("本批暂无工具，待 registry 第 2–5 批补齐", text)
                # Ensure no table data rows with tool_ids exist
                for line in text.splitlines():
                    if line.startswith("|") and "---" not in line and "tool_id" not in line:
                        self.fail(f"{group}: empty group catalog.md must not list tool rows: {line}")
            else:
                found_ids = set()
                for line in text.splitlines():
                    if line.startswith("|") and "---" not in line and "tool_id" not in line:
                        cols = [c.strip() for c in line.strip("|").split("|")]
                        if cols and cols[0]:
                            found_ids.add(cols[0])
                self.assertEqual(
                    found_ids,
                    expected_tools,
                    f"{group}: catalog tools mismatch: {found_ids} != {expected_tools}",
                )
                self.assertTrue(
                    found_ids.issubset(APPENDIX_TOOLS),
                    f"{group}: catalog contains tools outside Appendix",
                )

    def test_scripts_have_stub_annotations_and_dry_run(self) -> None:
        for group, meta in EXPECTED_GROUPS.items():
            script_path = SKILLS_DIR / group / "scripts" / meta["script"]
            self.assertTrue(script_path.exists(), f"Missing script {script_path}")
            code = script_path.read_text(encoding="utf-8")
            self.assertIn("桩", code, f"{script_path.name} missing '桩' annotation")

            proc = subprocess.run(
                [sys.executable, str(script_path), "--dry-run"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(
                proc.returncode,
                0,
                f"{script_path.name} --dry-run failed: {proc.stderr}",
            )
            self.assertIn("DRY-RUN", proc.stdout)


if __name__ == "__main__":
    unittest.main()
