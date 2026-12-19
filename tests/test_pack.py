import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
TREND = SKILLS / "nutrition-weight-trend"
MACRO = SKILLS / "nutrition-macros" / "scripts" / "check.py"


def run(script, *args, **env):
    return subprocess.run([sys.executable, str(script), *args], env=dict(os.environ, **env),
                          capture_output=True, text=True, cwd=ROOT.parent)


class Pack(unittest.TestCase):
    def test_definitions_and_routes(self):
        names = {p.parent.name for p in SKILLS.glob("*/SKILL.md")}
        self.assertEqual(len(names), 33)
        router = (SKILLS / "nutrition-plan" / "SKILL.md").read_text()
        self.assertEqual(set(re.findall(r"\$(nutrition-[a-z-]+)", router)), names - {"nutrition-plan"})
        for name in names:
            text = (SKILLS / name / "SKILL.md").read_text()
            self.assertTrue(text.startswith("---\nname: " + name + "\ndescription: "))
            self.assertGreater(len(json.loads(text.splitlines()[2][13:])), 40)
            for term in ("## Procedure", "## Worked decision", "## Basis", "Andrea Valdez", "2nd ed."):
                self.assertIn(term, text)
            self.assertIn(f"(skills/{name}/SKILL.md)", (ROOT / "README.md").read_text())

    def test_install_twice(self):
        with tempfile.TemporaryDirectory() as home:
            for n in (33, 0):
                p = run(ROOT / "install.py", CODEX_HOME=home)
                self.assertEqual(p.returncode, 0, p.stderr)
                self.assertIn(f"{n} new links", p.stdout)
            for source in SKILLS.glob("nutrition-*"):
                link = Path(home) / "skills" / source.name
                self.assertTrue(link.is_symlink())
                self.assertEqual(link.resolve(), source)

    def test_conflict_prevents_partial_install(self):
        with tempfile.TemporaryDirectory() as home:
            dest = Path(home) / "skills"
            sentinel = dest / "nutrition-weight-trend"
            dest.mkdir()
            sentinel.write_text("unchanged")
            p = run(ROOT / "install.py", CODEX_HOME=home)
            self.assertNotEqual(p.returncode, 0)
            self.assertEqual(list(dest.iterdir()), [sentinel])
            self.assertEqual(sentinel.read_text(), "unchanged")

    def trend(self, data=None, valid=True):
        with tempfile.TemporaryDirectory() as d:
            path = TREND / "example.csv"
            if data is not None:
                path = Path(d) / "fixture.csv"
                path.write_text(data)
            p = run(TREND / "scripts" / "trend.py", str(path))
        if valid:
            self.assertEqual(p.returncode, 0, p.stderr)
            return json.loads(p.stdout)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("Input error", p.stderr)

    def test_matched_comparison(self):
        self.assertEqual(self.trend(), dict(status="partial", matched_pairs=6,
                         excluded_pairs=[7], missing_dates=["2025-01-19"],
                         first_kg=80, second_kg=79.6, change_kg=-0.4, change_pct=-0.5))

    def test_complete_reordered(self):
        lines = (TREND / "example.csv").read_text().splitlines()
        lines[-1] += "80.6"
        r = self.trend("\n".join([lines[0]] + lines[:0:-1]))
        self.assertEqual(r["status"], "complete")
        self.assertEqual(r["matched_pairs"], 7)
        self.assertEqual(r["change_kg"], -0.4)
        self.assertEqual(r["first_kg"], 80.143)

    def test_few_observations(self):
        rows = (TREND / "example.csv").read_text().splitlines()
        for i in range(1, 6):
            rows[i] = rows[i].split(",")[0] + ","
        r = self.trend("\n".join(rows))
        self.assertEqual(r["status"], "insufficient pairs")
        self.assertNotIn("change_kg", r)

    def test_bad_rows(self):
        data = (TREND / "example.csv").read_text()
        for old, new in [("date,kg", "date,lb"), ("01-06", "01-07"), ("01-06", "01-02"),
                         ("80.2", "0"), ("80.2", "nan"), ("80.2", "inf"), ("80.2", "80,2")]:
            self.trend(data.replace(old, new), valid=False)

    def macro(self, *args):
        p = run(MACRO, "--kcal", "2300", "--protein", "140", "--fat", "80", *args)
        self.assertEqual(p.returncode, 0, p.stderr)
        return json.loads(p.stdout)

    def test_macro_gap(self):
        self.assertEqual(self.macro("--carbs", "250"), dict(estimated_kcal=2280, difference_kcal=-20))
        self.assertEqual(self.macro("--carbs", "260")["difference_kcal"], 20)

    def test_missing_and_zero_are_distinct(self):
        self.assertEqual(self.macro(), dict(residual_carbs_g=255))
        self.assertEqual(self.macro("--carbs", "0")["estimated_kcal"], 1280)
        self.assertEqual(self.macro("--carbs", "255")["difference_kcal"], 0)

    def test_impossible_or_invalid_quantities(self):
        for kcal, fat in [("1200", "80"), ("0", "0"), ("nan", "0"), ("2400", "-1"), ("inf", "0")]:
            p = run(MACRO, "--kcal", kcal, "--protein", "140", "--fat", fat)
            self.assertNotEqual(p.returncode, 0)
            self.assertIn("error:", p.stderr)


if __name__ == "__main__":
    unittest.main()
