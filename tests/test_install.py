import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "install.py"
NAME = "english-paper-writing"


def digest(path):
    return {str(p.relative_to(path)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in path.rglob("*") if p.is_file()}


class InstallTests(unittest.TestCase):
    def invoke(self, target, *extra):
        return subprocess.run([sys.executable, str(SCRIPT), "--target", str(target), *extra],
                              capture_output=True, text=True, encoding="utf-8")

    def test_install_and_preserve_existing(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            first = self.invoke(target)
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertEqual(digest(target / NAME), digest(ROOT / "skills" / NAME))
            note = target / NAME / "local-note.txt"
            note.write_text("user content", encoding="utf-8")
            before = digest(target / NAME)
            again = self.invoke(target)
            self.assertNotEqual(again.returncode, 0)
            self.assertEqual(before, digest(target / NAME))

    def test_replace_preserves_backup(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            old = target / NAME
            old.mkdir(parents=True)
            (old / "old-content.txt").write_text("preserve this", encoding="utf-8")
            result = self.invoke(target, "--replace")
            self.assertEqual(result.returncode, 0, result.stderr)
            backups = list((Path(tmp) / "skill-backups").iterdir())
            self.assertEqual(len(backups), 1)
            self.assertEqual((backups[0] / "old-content.txt").read_text(encoding="utf-8"), "preserve this")
            self.assertEqual(digest(old), digest(ROOT / "skills" / NAME))

    def test_overlapping_source_rejected(self):
        before = digest(ROOT / "skills" / NAME)
        result = self.invoke(ROOT / "skills", "--replace")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(before, digest(ROOT / "skills" / NAME))


if __name__ == "__main__":
    unittest.main()
