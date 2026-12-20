"""Try an order check and preview a Langfuse score without either service."""

import sqlite3
from contextlib import closing
from unittest.mock import Mock, patch

import crogent


def inspect_order(ref, expected):
    check = crogent.db_row("shop", "orders", {"ref": ref, "status": expected})
    # Only the sample's two fields are evaluated here. A workspace runs real checks.
    fields = check["where"]
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE orders (ref TEXT PRIMARY KEY, status TEXT)")
        db.execute("INSERT INTO orders VALUES ('ORD-4120', 'confirmed')")

        def compare():
            row = db.execute("SELECT status FROM orders WHERE ref = ?", (fields["ref"],)).fetchone()
            actual = row[0] if row else "missing"
            verdict = "passed" if row and actual == fields["status"] else "failed"
            print(f"{ref}  {actual:<10}  {verdict}")
            return verdict

        missing = compare()
        db.execute("INSERT INTO orders VALUES ('ORD-4121', 'pending')")
        pending = compare()
        db.execute("UPDATE orders SET status = 'confirmed' WHERE ref = 'ORD-4121'")
        return missing, pending, compare()


def preview_score(verdict):
    """Capture the real SDK adapter's call using a fictional run and client."""
    trace = "0123456789abcdef0123456789abcdef"
    run = {"id": 7, "run_id": trace, "status": verdict}
    client = Mock(spec=["create_score"])
    with patch("crogent.client.get_run", return_value=run):
        if not crogent.score_langfuse(client, run["id"], trace):
            raise RuntimeError("SDK declined the sample score")
    score = client.create_score.call_args.kwargs
    print(f"Preview  {score['name']} = {score['value']}")
    return score


if __name__ == "__main__":
    outcomes = inspect_order("ORD-4121", "confirmed")
    preview_score(outcomes[0])
    preview_score(outcomes[-1])
