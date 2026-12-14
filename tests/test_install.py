import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import check_skills  # noqa: E402


class InstallTests(unittest.TestCase):
    def setUp(self):
        holder = tempfile.TemporaryDirectory()
        self.addCleanup(holder.cleanup)
        self.project = Path(holder.name)

    def install(self, *args):
        return subprocess.run(
            ["bash", str(REPO / "scripts" / "install.sh"), *args],
            capture_output=True, text=True, check=False)

    def test_project_install_keeps_the_links_working(self):
        result = self.install("--project", str(self.project))
        self.assertEqual(result.returncode, 0, result.stderr)
        base = self.project / ".agents"
        installed = sorted(p.name for p in (base / "skills").iterdir())
        expected = sorted(p.name for p in (REPO / "skills").iterdir()
                          if p.is_dir())
        self.assertEqual(installed, expected)
        errors, _count = check_skills.check(base)
        self.assertEqual(errors, [])

    def test_reinstall_replaces_the_skill(self):
        self.install("--project", str(self.project))
        stale = self.project / ".agents" / "skills" / "oca-git" / "stale.md"
        stale.write_text("old", encoding="utf-8")
        self.install("--project", str(self.project))
        self.assertFalse(stale.exists())

    def test_unknown_argument(self):
        result = self.install("--global")
        self.assertEqual(result.returncode, 2)
        self.assertIn("usage", result.stderr)


if __name__ == "__main__":
    unittest.main()
