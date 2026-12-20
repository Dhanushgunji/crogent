"""Build the Colab walkthrough from the same code that runs locally."""
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
cells = []


def cell(kind, text):
    data = dict(cell_type=kind, source=text.strip().splitlines(True), metadata={})
    if kind == "code":
        data.update(execution_count=None, outputs=[])
    cells.append(data)


source = (root / "first_check.py").read_text(encoding="utf-8-sig")
install = (root / "requirements.txt").read_text(encoding="utf-8-sig").strip()
cell("markdown", """# Did the order go through?
An agent said **ORD-4121 is confirmed**. Run all cells to see what the order table says.

The first cell downloads the public Python SDK. Everything else runs in memory with fictional data. No Crogent workspace, provider credentials or language model required.""")
cell("code", f'%pip install -q "{install}"')
cell("markdown", """## 1. Look for the right order
The SDK defines the check. A small SQLite example compares the fields locally in place of the hosted verifier. A different order is already confirmed. Then our order appears as pending and finally becomes confirmed.""")
cell("code", source[:source.index("def preview_score")])
cell("code", 'outcomes = inspect_order("ORD-4121", "confirmed")')
cell("markdown", """## 2. Read the evidence
You should see **failed, failed, passed**. At first, only a different order exists. Then the right order appears with the wrong status. Only the final check supports the claim.

Try changing the reference above to **ORD-9999** and rerun that cell. All three checks should fail because the shop only writes ORD-4121 during the exercise.""")
cell("markdown", """## 3. Preview a Langfuse score
The real SDK adapter reads a simulated run and writes to a mock client. Compare the first and last verdicts. The score ID stays the same for the same run and trace. No scores leave the notebook.""")
cell("code", source[source.index("def preview_score"):source.index("if __name__")] +
     "first = preview_score(outcomes[0])\nlast = preview_score(outcomes[-1])\nassert first['score_id'] == last['score_id']")
cell("markdown", """[Connect a real trace](https://github.com/Dhanushgunji/crogent/blob/main/docs/langfuse.md) · [Try a refund](https://github.com/Dhanushgunji/crogent-examples) · [Explore the dashboard](https://crogent.codela.in/demo)""")
notebook = dict(cells=cells, nbformat=4, nbformat_minor=4,
                metadata={"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}})
path = root / "first_check.ipynb"
if "--check" in sys.argv:
    if json.loads(path.read_text(encoding="utf8")) != notebook:
        raise SystemExit("Regenerate with python .github/notebook.py")
    scope = {}
    for entry in cells[2:]:
        if entry["cell_type"] == "code":
            exec("".join(entry["source"]), scope)
    assert scope["outcomes"] == ("failed", "failed", "passed")
    assert scope["inspect_order"]("ORD-9999", "confirmed") == ("failed",) * 3
    assert scope["first"]["value"] == "failed" and scope["last"]["value"] == "passed"
else:
    path.write_text(json.dumps(notebook, indent=1) + "\n", encoding="utf8")
