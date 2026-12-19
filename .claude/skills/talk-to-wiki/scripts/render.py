import json
import re
import sys
from pathlib import Path

REQUIRED_PLAN_KEYS = ("planId", "version", "source", "summary", "changes")
REQUIRED_CHANGE_KEYS = ("id", "type", "title", "rationale", "evidence")
ALLOWED_TYPES = ("update", "create", "move", "trash", "restore")
PLACEHOLDER = "__PLAN_JSON__"
PAGE_STATUSES = ("Kanon", "Entwurf", "Idee", "Offen", "Data", "Struktur")
STATUS_LINE_PATTERN = re.compile(
    rf"\*\*Status:\*\* (?:{'|'.join(PAGE_STATUSES)}) \(Stand \d{{4}}-\d{{2}}-\d{{2}}\)"
)


def validate(plan):
    for key in REQUIRED_PLAN_KEYS:
        if key not in plan:
            raise SystemExit(f"Plan: Feld '{key}' fehlt")
    seen_ids = set()
    for change in plan["changes"]:
        for key in REQUIRED_CHANGE_KEYS:
            if not change.get(key):
                raise SystemExit(f"Änderung {change.get('id', '?')}: Feld '{key}' fehlt oder ist leer")
        if change["type"] not in ALLOWED_TYPES:
            raise SystemExit(f"Änderung {change['id']}: Typ '{change['type']}' unbekannt")
        if change["id"] in seen_ids:
            raise SystemExit(f"Änderung {change['id']}: ID doppelt")
        seen_ids.add(change["id"])
        if change["type"] in ("update", "move", "trash", "restore") and not change.get("pageUrl"):
            raise SystemExit(f"Änderung {change['id']}: pageUrl fehlt")
        if change["type"] == "update" and ("before" not in change or "after" not in change):
            raise SystemExit(f"Änderung {change['id']}: before und after sind für update Pflicht")
        if change["type"] == "create" and "after" not in change:
            raise SystemExit(f"Änderung {change['id']}: after ist für create Pflicht")
        if change["type"] in ("update", "create") and not STATUS_LINE_PATTERN.match(change["after"]):
            raise SystemExit(f"Änderung {change['id']}: after muss mit einer gültigen Statuszeile beginnen")


def main():
    plan_path = Path(sys.argv[1])
    template_path = Path(__file__).resolve().parent.parent / "assets" / "review.html"
    output_path = plan_path.with_name(f"review-v{json.loads(plan_path.read_text())['version']}.html")
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    validate(plan)
    serialized_plan = json.dumps(plan, ensure_ascii=False).replace("</", "<\\/")
    template = template_path.read_text(encoding="utf-8")
    output_path.write_text(template.replace(PLACEHOLDER, serialized_plan), encoding="utf-8")
    print(output_path)


main()
