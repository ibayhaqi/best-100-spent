import os
import subprocess
import sys
import tempfile
import unittest

EXPECTED = (
    "In March I paid $100 for a pawnshop pressure washer, its wand "
    "cracked; a $6 O-ring fixed it, and by August 14 neighbours paid "
    "me $2,300 for their driveways. The 14th was my old landlord, who "
    "kept my deposit over a dirty patio — now he books me every "
    "spring, on that same O-ring."
)


def run_entry(tmpdir):
    out = os.path.join(tmpdir, "entry.txt")
    result = subprocess.run(
        [sys.executable, os.path.join(os.path.dirname(__file__), "..", "main.py"), out],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    with open(out, encoding="utf-8") as f:
        return f.read()


class TestEntry(unittest.TestCase):
    def test_entry_format(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            content = run_entry(tmpdir)
        lines = content.splitlines()
        self.assertEqual(len(lines), 1, "entry must be exactly one line")
        entry = lines[0]
        self.assertTrue(1 <= len(entry) <= 280, f"entry length {len(entry)} out of range")
        self.assertTrue(entry.strip(), "entry must be non-whitespace")
        self.assertEqual(entry, EXPECTED)

    def test_character_count(self):
        self.assertEqual(len(EXPECTED), 278)

    def test_utf8_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            content = run_entry(tmpdir)
        self.assertEqual(content.encode("utf-8").decode("utf-8"), content)


if __name__ == "__main__":
    unittest.main()
