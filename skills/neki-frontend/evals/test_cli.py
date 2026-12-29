"""Black-box regression tests. Only temporary fixtures are changed."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]


def run(script, *args):
    return subprocess.run([sys.executable, "-B", str(SKILL / "scripts" / script), *args],
                          capture_output=True, text=True, timeout=10)


class Checks(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)

    def test_markup(self):
        source = self.root / "app.tsx"
        source.write_text("""<div
 onClick={() => {}}>Secret123</div>
<span onClick={save}>Save</span>
<a href="#" target="_blank">Link</a>
""", encoding="utf-8")
        result = run("scan.py", source)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(result.stdout.count("FE-085"), 2)
        for rule in ["stub", "hash-link", "blank-rel"]:
            self.assertIn(rule, result.stdout)
        self.assertIn("app.tsx:4:", result.stdout)
        self.assertNotIn("Secret123", result.stdout)

    def test_styles_and_copy(self):
        # Indonesian marketing copy exercises multilingual detection.
        page = self.root / "card.vue"
        page.write_text("""<h2 class="focus:outline-none overflow-x-hidden">Solusi Terpadu Masa Depan</h2>
<style>.hero {color: #aBcD12}</style>""", encoding="utf-8")
        result = run("scan.py", page)
        for rule in ["FE-031", "FE-083", "FE-041", "FE-006"]:
            self.assertIn(rule, result.stdout)
        self.assertEqual(len(result.stdout.splitlines()), 4)

    def test_safe_examples(self):
        source = self.root / "view.html"
        source.write_text("""<!-- <span onclick="stub()">Seamless</span> -->
<a href="#abc" target="_blank" rel="noopener">Go</a>
<button onClick={() => save()}>Save</button>
<div data-onclick="save" class="focus:outline-visible"></div>
<style>/* color: #fff */ .card {color:var(--ink)}</style>""", encoding="utf-8")
        result = run("scan.py", source)
        self.assertEqual((result.returncode, result.stdout), (0, ""))

    def test_read_only_directory(self):
        path = self.root / "project"
        path.mkdir()
        file = path / "view.blade.php"
        file.write_text('<a href="#">Go</a>', encoding="utf-8")
        outside = self.root / "other.jsx"
        outside.write_text('<span onClick={save}/>', encoding="utf-8")
        (path / "vendor").mkdir()
        shutil.copy(outside, path / "vendor" / "other.jsx")
        (path / "link.jsx").symlink_to(outside)
        def snapshot():
            return [(p, p.stat().st_mtime_ns, p.read_bytes() if p.is_file() else None)
                    for p in sorted(self.root.rglob("*"))]
        before = snapshot()
        result = run("scan.py", path)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("view.blade.php:1: FE-005", result.stdout)
        self.assertNotIn("FE-085", result.stdout)
        self.assertEqual(before, snapshot())
        self.assertEqual(run("scan.py", path / "link.jsx").returncode, 2)
        self.assertEqual(run("scan.py", path / "missing").returncode, 2)

    def test_structure(self):
        copy = self.root / "skill"
        shutil.copytree(SKILL, copy)
        result = run("check.py", copy)
        self.assertEqual(result.returncode, 0, result.stderr)
        for name, old, new in (
            ("references/rules-fe.md", "FE-001 [P0]", "FE-002 [P0]"),
            ("references/adapter-desktop.md", "FE-153 [P0]", "FE-153 [P1]"),
            ("SKILL.md", "FE-153 · H", "FE-154 · H"),
            ("SKILL.md", "(references/rules-fe.md)", "(references/missing.md)"),
            ("SKILL.md", "(references/rules-fe.md)", "(references/rules-fe.md#missing)"),
        ):
            with self.subTest(name=name, old=old):
                file = copy / name
                clean = file.read_text(encoding="utf-8")
                self.assertIn(old, clean)
                file.write_text(clean.replace(old, new), encoding="utf-8")
                self.assertEqual(run("check.py", copy).returncode, 1)
                file.write_text(clean, encoding="utf-8")

    def test_related_candidates_are_actionable(self):
        source = self.root / "menu.jsx"
        source.write_text("""<a onClick={() => {}} href="#" target="_blank">Link</a>
<button onClick={function () {}}>Action</button>
<button onclick="">Save</button>
<style>.a{color:#fff;background:#456}</style>""", encoding="utf-8")
        result = run("scan.py", source)
        self.assertEqual(result.stdout.count("stub"), 3, result.stdout)
        self.assertIn("blank-rel", result.stdout)
        self.assertIn("hash-link", result.stdout)
        self.assertEqual(len(set(result.stdout.splitlines())), 7)


if __name__ == "__main__":
    unittest.main()
