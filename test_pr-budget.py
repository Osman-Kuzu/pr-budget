import subprocess, sys, tempfile, unittest
from pathlib import Path

class T(unittest.TestCase):
    def test_over(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            subprocess.run(["git", "init", "-b", "main"], cwd=root, check=True, capture_output=True)
            subprocess.run(["git", "config", "user.email", "t@example.com"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "t"], cwd=root, check=True)
            (root / "a.txt").write_text("one\n", encoding="utf-8")
            subprocess.run(["git", "add", "a.txt"], cwd=root, check=True)
            subprocess.run(["git", "commit", "-m", "a"], cwd=root, check=True, capture_output=True)
            (root / "a.txt").write_text("one\ntwo\nthree\n", encoding="utf-8")
            r = subprocess.run([sys.executable, "pr-budget.py", str(root), "1"], capture_output=True, text=True, cwd=Path(__file__).parent)
        self.assertEqual(r.returncode, 1)
        self.assertIn("added: 2", r.stdout)
        self.assertIn("pr-budget: over", r.stdout)

if __name__ == "__main__":
    unittest.main()
