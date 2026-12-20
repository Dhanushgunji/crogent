"""Validate local references and syntax without running contributed snippets."""
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
for path in root.rglob("*.md"):
    text = path.read_text(encoding="utf8")
    for ref in re.findall(r'(?:\]\(|(?:src|srcset|href)=")([^")\s]+)', text):
        if ref.startswith(("https://", "#")):
            continue
        file = (path.parent / ref.split("#")[0]).resolve()
        if root not in file.parents or not file.is_file():
            raise SystemExit(f"Missing reference in {path.name}: {ref}")
    for snippet in re.findall(r"```python\n(.*?)```", text, re.S):
        compile(snippet, path.name, "exec")
