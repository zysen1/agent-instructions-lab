import copy
import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from shotlist import FIELDS, load_plan

HERE = Path(__file__).resolve().parent
SAMPLE = HERE / "素材.csv"
EXPECTED = json.loads((HERE / "预期结果.json").read_text(encoding="utf-8"))


class ShotlistTest(unittest.TestCase):
    def test_registered_example(self):
        self.assertEqual(load_plan(SAMPLE), EXPECTED)

    def test_missing_source_and_unconfirmed(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "素材.csv"
            with path.open("w", encoding="utf-8-sig", newline="") as f:
                writer = csv.writer(f)
                writer.writerows([FIELDS, ["S07", 1, "镜头", 6, " ", "待确认"]])
            self.assertEqual(load_plan(path), {
                "镜头表": [], "待核表": [{"编号": "S07", "原因": ["缺来源", "使用范围待确认"]}], "可用总秒数": 0,
            })

    def test_duplicate_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "素材.csv"
            rows = SAMPLE.read_text(encoding="utf-8").splitlines()
            path.write_text("\n".join(rows + [rows[1]]), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "编号缺失或重复"):
                load_plan(path)

    def test_viewer_output_accepted_and_bad_cut_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "候选.json"
            command = [sys.executable, str(HERE / "shotlist.py"), str(SAMPLE), "--check", str(path)]
            for wrong in (False, True):
                with self.subTest(insert_unapproved=wrong):
                    result = copy.deepcopy(EXPECTED)
                    if wrong:
                        result["镜头表"].append({"编号": "S04", "画面": "第三方活动的现场", "时长秒": 4, "来源记录": "演示记录.md#s04"})
                        result["待核表"].pop()
                        result["可用总秒数"] += 4
                    path.write_text(json.dumps(result), encoding="utf-8")
                    run = subprocess.run(command, capture_output=True, text=True)
                    self.assertEqual(run.returncode, 1 if wrong else 0, run.stderr)


if __name__ == "__main__":
    unittest.main()
