import csv
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
for skill in ("tt-script", "tt-human", "tt-audit"):
    sys.path.insert(0, str(ROOT / "skills" / skill / "scripts"))

import audit  # noqa: E402
import beats  # noqa: E402
import hooklint  # noqa: E402
import slop  # noqa: E402


class Tools(unittest.TestCase):
    def test_hooklint(self):
        self.assertEqual(hooklint.lint("قبل أن تشتري عطرًا، انظر إلى هذا"), [])
        self.assertIn("opens with a greeting", hooklint.lint("مرحبًا بكم"))
        self.assertIn("opens with a greeting", hooklint.lint("Hey guys"))
        self.assertTrue(hooklint.lint("Stop [habit] now"))
        self.assertTrue(hooklint.lint("word " * 15))

    def test_beats(self):
        result = beats.timeline(["one two", "", "three four"], 120)
        self.assertEqual([(s, e) for s, e, _ in result], [(0, 1), (1, 2)])
        self.assertEqual(beats.warnings(result, 35), [])
        self.assertEqual(len(beats.warnings(result, 1)), 1)
        self.assertTrue(beats.warnings([], 35))

    def test_slop(self):
        self.assertEqual(slop.find("عطر برائحة العود، ثمنه مكتوب على العلبة"), [])
        self.assertEqual(slop.find("سطر\nأطلق العنان لأناقتك")[0][0], 2)
        self.assertTrue(slop.find("هل تساءلت يومًا"))
        self.assertTrue(slop.find("It\u2019s not just a perfume"))
        self.assertTrue(slop.find("Libérez votre potentiel"))

    def test_audit(self):
        with open(ROOT / "skills/tt-audit/sample.csv", encoding="utf-8", newline="") as handle:
            results = audit.analyse(list(csv.DictReader(handle)))
        self.assertEqual(results[0]["title"], "Example: two scents compared")
        self.assertAlmostEqual(results[0]["vs_median"], 5400 / 2100)
        self.assertTrue(any("hook" in note for note in results[-1]["notes"]))
        empty = dict.fromkeys(audit.REQUIRED, "")
        self.assertIsNone(audit.analyse([empty])[0]["watch"])


class Package(unittest.TestCase):
    def test_skills(self):
        folders = sorted((ROOT / "skills").iterdir())
        self.assertEqual(len(folders), 8)
        for folder in folders:
            text = (folder / "SKILL.md").read_text(encoding="utf-8")
            self.assertRegex(text, rf"\A---\nname: {folder.name}\ndescription: .+\n---\n")
            for link in re.findall(r"\]\(([^)]+)\)", text):
                self.assertTrue((folder / link).exists(), link)

    def test_json(self):
        for path in ROOT.glob(".claude-plugin/*.json"):
            json.loads(path.read_text(encoding="utf-8"))
        hooks = json.loads((ROOT / "skills/tt-script/scripts/hooks.json").read_text(encoding="utf-8"))
        self.assertEqual(len({hook["id"] for hook in hooks}), 20)


if __name__ == "__main__":
    unittest.main()
