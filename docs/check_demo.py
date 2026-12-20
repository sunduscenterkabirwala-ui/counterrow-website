"""Offline review of public HTML while both interactive hosts are paused."""
import re
from pathlib import Path

RULES = {
    "merchant": r"\bapp\.counterrow\.com\b",
    "shop": r"\bdemo\.counterrow\.com\b",
    "availability": r"\b(?:cloud demo|live now|live today)\b",
    "pilot": r"built and tested in a real shop",
}


def findings(root):
    home = root / "index.html"
    if not home.exists() or 'id="inside-system"' not in home.read_text():
        yield "index.html missing screenshot target"
    for page in sorted(root.glob("*.html")):
        source = page.read_text()
        for rule, pattern in RULES.items():
            matches = list(re.finditer(pattern, source, re.I))
            if matches:
                lines = sorted({source.count("\n", 0, m.start()) + 1 for m in matches})
                yield f"{page.name} {rule} x{len(matches)} lines {lines}"


if __name__ == "__main__":
    issues = list(findings(Path(__file__).resolve().parents[1]))
    for issue in issues:
        print(issue)
    raise SystemExit(bool(issues))
