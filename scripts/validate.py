#!/usr/bin/env python3
"""Static check for sports-skill. No third-party dependencies."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "references"
errors = []
prefixes = {
    "BG": ("basketball-guard-moves.md", 18),
    "BX": ("basketball-streetball.md", 6),
    "BA": ("basketball-advanced.md", 30),
    "BR": ("basketball-receiving.md", 32),
    "BH": ("basketball-handling.md", 24),
    "BS": ("basketball-shooting.md", 33),
    "BT": ("basketball-team.md", 18),
    "FD": ("football-dribbling.md", 28),
    "FS": ("football-finishing.md", 26),
    "FT": ("football-team.md", 25),
}
actions = set()
for prefix, (name, initial_minimum) in prefixes.items():
    path = REF / name
    if not path.is_file():
        errors.append(f"Missing {path}")
        continue
    rows = re.findall(r"^\| (" + prefix + r"\d{2,}) .+$", path.read_text(encoding="utf-8"), re.M)
    if len(rows) < initial_minimum:
        errors.append(f"{prefix}: below initial baseline {initial_minimum}: {len(rows)}")
    for action in rows:
        if action in actions:
            errors.append(f"Duplicate {action}")
        actions.add(action)
    for line in path.read_text(encoding="utf-8").splitlines():
        if re.match(r"^\| " + prefix + r"\d+ ", line) and len(line.split("|")) != 7:
            errors.append(f"Malformed action row: {line[:80]}")
combos = set()
for prefix, name in (("BC", "basketball-combos.md"), ("FC", "football-combos.md")):
    path = REF / name
    rows = re.findall(r"^\| (" + prefix + r"\d{2,}) .+$", path.read_text(encoding="utf-8"), re.M)
    minimum = 46 if prefix == "BC" else 18
    if len(rows) < minimum:
        errors.append(f"{prefix}: below baseline {minimum}")
    for combo in rows:
        if combo in combos:
            errors.append(f"Duplicate {combo}")
        combos.add(combo)
camera_ids = set()
camera_specs = {
    "CA": ("basketball-camera-angles.md", 8),
    "CM": ("basketball-camera-movement.md", 12),
    "CP": ("basketball-cinematography.md", 5),
    "CS": ("basketball-shot-sequences.md", 8),
}
for prefix, (name, minimum) in camera_specs.items():
    path = REF / name
    if not path.is_file():
        errors.append(f"Missing {path}")
        continue
    rows = re.findall(r"^\| (" + prefix + r"\d{2,})[ |].*$", path.read_text(encoding="utf-8"), re.M)
    if len(rows) < minimum:
        errors.append(f"{prefix}: below camera baseline {minimum}: {len(rows)}")
    for camera_id in rows:
        if camera_id in camera_ids:
            errors.append(f"Duplicate camera ID {camera_id}")
        camera_ids.add(camera_id)

skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
if not skill.startswith("---\nname: sports-skill\n") or "\ndescription:" not in skill:
    errors.append("Invalid skill entry metadata")
if "默认 AUTO" not in skill or "INTERACTIVE" not in skill or "模糊时给出 3–5" in skill:
    errors.append("Missing or contradictory AUTO/INTERACTIVE routing")
for path in [ROOT / "SKILL.md", ROOT / "README.md", *REF.glob("*.md")]:
    content = path.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)]+)\)", content):
        if "://" in target or target.startswith("#"):
            continue
        target = target.split("#", 1)[0]
        if target and not (path.parent / target).exists():
            errors.append(f"Broken link {path.name}: {target}")
    for camera_id in set(re.findall(r"\b(?:CA|CM|CP|CS)\d{2,}\b", content)):
        if camera_id not in camera_ids:
            errors.append(f"Unknown camera ID {camera_id} in {path.name}")
    for token in set(re.findall(r"\b(?:BG|BX|BA|BR|BH|BS|BT|FD|FS|FT|BC|FC)\d{2,}\b", content)):
        if token not in actions | combos:
            errors.append(f"Unknown action/combination {token} in {path.name}")
for path in REF.glob("*.md"):
    if f"references/{path.name}" not in skill:
        errors.append(f"Missing root route: {path.name}")
for name in ("basketball-signatures.md", "football-signatures.md"):
    content = (REF / name).read_text(encoding="utf-8")
    rows = [line for line in content.splitlines() if line.startswith("| ") and not line.startswith("| 球员")]
    if len(rows) < 20:
        errors.append(f"{name}: below initial 20 signatures")
    for row in rows:
        if not re.search(r"\b(?:BG|BX|BA|BR|BH|BS|BT|FD|FS|FT)\d{2,}\b", row):
            errors.append(f"No action reference in {name}: {row[:60]}")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"PASS: {len(actions)} action IDs, {len(combos)} combo IDs, {len(camera_ids)} camera IDs, {len(list(REF.glob('*.md')))} reference files; links and root routes checked.")
