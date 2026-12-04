import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

LI = Path(__file__).resolve().parent.parent / "scripts" / "li.py"


def run(*args, cwd):
    return subprocess.run([sys.executable, str(LI), *args], cwd=cwd, capture_output=True, text=True)


class LiTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ws = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_init_creates_and_never_overwrites(self):
        r = run("init", ".", cwd=self.ws)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((self.ws / "linkedinio.yaml").exists())
        (self.ws / "context" / "voice.md").write_text("mine")
        run("init", ".", cwd=self.ws)
        self.assertEqual((self.ws / "context" / "voice.md").read_text(), "mine")

    def test_init_refuses_engine_repo(self):
        r = run("init", str(LI.parent.parent), cwd=self.ws)
        self.assertNotEqual(r.returncode, 0)

    def test_utm(self):
        r = run("utm", "2026-12-01-day-three", "https://example.com/p?a=1", cwd=self.ws)
        self.assertIn("a=1", r.stdout)
        self.assertIn("utm_content=2026-12-01-day-three", r.stdout)

    def test_metrics_and_score(self):
        run("init", ".", cwd=self.ws)
        pub = self.ws / "posts" / "published"
        for slug, hook in [("a", "H1"), ("b", "H2"), ("c", "H1")]:
            (pub / f"{slug}.md").write_text(f"---\naudience: patients\nhook: {hook}\nformat: P1\n---\ntext\n")
        run("add-metrics", "a", "impressions=1,000", "comments=10", "site_clicks=10", cwd=self.ws)
        run("add-metrics", "b", "impressions=1000", "comments=2", "site_clicks=1", cwd=self.ws)
        run("add-metrics", "c", "impressions=1000", "comments=3", "site_clicks=2", cwd=self.ws)
        run("add-metrics", "c", "impressions=2000", cwd=self.ws)  # update, not duplicate
        rows = list(csv.DictReader((self.ws / "insights" / "metrics.csv").open()))
        self.assertEqual(len(rows), 3)
        r = run("score", "--json", cwd=self.ws)
        self.assertEqual(r.returncode, 0, r.stderr)
        out = json.loads(r.stdout)
        self.assertEqual(out["posts"][0]["slug"], "a")
        self.assertEqual(out["groups"]["hook"]["H1"]["runs"], 2)
        self.assertIn("by hook", run("score", cwd=self.ws).stdout)

    def test_readability(self):
        simple = run("readability", "The cat sat. It was warm. We went home.", cwd=self.ws)
        hard = run("readability", "Multidisciplinary interdisciplinary collaboration necessitates comprehensive organizational transformation initiatives.", cwd=self.ws)
        g = lambda r: float(r.stdout.split()[1])
        self.assertLess(g(simple), 4)
        self.assertGreater(g(hard), 12)
        self.assertIn("long words", hard.stdout)

    def test_status(self):
        run("init", ".", cwd=self.ws)
        self.assertTrue((self.ws / "CLAUDE.md").exists())
        self.assertTrue((self.ws / ".claude" / "settings.json").exists())
        (self.ws / "ideas" / "backlog.md").write_text(
            "## New\n### I-001 · Good\n- Audience: patients\n- Score: x = 33/40\n- Status: new\n"
            "### I-002 · Needs me\n- Audience: doctors\n- Score: x = 35/40\n- Status: new · needs owner input\n"
            "## Used and dropped\n### I-003 · Old\n- Score: x = 39/40\n- Status: dropped\n")
        (self.ws / "posts" / "drafts" / "2026-12-01-a.md").write_text("---\naudience: patients\nstatus: ready\n---\nx\n")
        r = run("status", "--json", cwd=self.ws)
        self.assertEqual(r.returncode, 0, r.stderr)
        out = json.loads(r.stdout)
        self.assertEqual([i["id"] for i in out["ideas_ready"]], ["I-001"])
        self.assertEqual([i["id"] for i in out["needs_owner"]], ["I-002"])
        self.assertEqual(len(out["drafts_to_rate"]), 1)
        r2 = run("--workspace", str(self.ws), "status", cwd=LI.parent)
        self.assertEqual(r2.returncode, 0, r2.stderr)
        d = self.ws / "posts" / "drafts" / "2026-12-01-a.md"
        d.write_text("---\nstatus: ready\n---\n## Brief\nlong brief words here.\n## Version A\nShort. Post.\n## Version B\nOther.\n")
        r3 = run("readability", str(d), "--section", "Version A", cwd=self.ws)
        self.assertIn("2 words", r3.stdout)

    def test_bad_metric_rejected(self):
        run("init", ".", cwd=self.ws)
        r = run("add-metrics", "a", "likes=5", cwd=self.ws)
        self.assertNotEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main()
