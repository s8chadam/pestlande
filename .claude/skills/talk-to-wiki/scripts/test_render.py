import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RENDER_SCRIPT = Path(__file__).resolve().parent / "render.py"
STATUS_LINE = "**Status:** Entwurf (Stand 2026-12-19)"
VALID_PLAN = {
    "planId": "20261219-1200",
    "version": 1,
    "source": "Test",
    "summary": "Test",
    "changes": [
        {
            "id": "c1",
            "type": "create",
            "title": "Seite anlegen",
            "rationale": "Test",
            "evidence": "Test",
            "after": f"{STATUS_LINE}\n\nInhalt",
        }
    ],
}


def render_with_content(after):
    plan = copy.deepcopy(VALID_PLAN)
    plan["changes"][0]["after"] = after
    with tempfile.TemporaryDirectory() as directory:
        plan_path = Path(directory) / "plan.json"
        plan_path.write_text(json.dumps(plan), encoding="utf-8")
        return subprocess.run(
            [sys.executable, "-I", str(RENDER_SCRIPT), str(plan_path)],
            capture_output=True,
            text=True,
        )


class StatusLineTest(unittest.TestCase):
    def test_accepts_every_status(self):
        for status in ("Kanon", "Entwurf", "Idee", "Offen", "Data", "Struktur"):
            with self.subTest(status=status):
                result = render_with_content(f"**Status:** {status} (Stand 2026-12-19)\n\nInhalt")
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_accepts_note_behind_status_line(self):
        result = render_with_content(f"{STATUS_LINE}. Hinweis\n\nInhalt")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_rejects_content_without_valid_status_line(self):
        rejected_contents = (
            "Inhalt",
            "",
            f"Inhalt\n\n{STATUS_LINE}",
            "**Status:** Protokoll (Stand 2026-12-19)",
            "**Status:** Entwurf mit Ideen (Stand 2026-12-19)",
            "**Status:** Entwurf",
        )
        for after in rejected_contents:
            with self.subTest(after=after):
                result = render_with_content(after)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Statuszeile", result.stderr)


if __name__ == "__main__":
    unittest.main()
