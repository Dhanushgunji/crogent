# Add an order verdict to a Langfuse trace

A tool can return successfully while the order is still pending. Keep the execution trace in Langfuse and add a separate categorical score, `crogent.verification`, for the evidence behind the confirmation.

[Preview the score without credentials](../first_check.ipynb) · [Run the local example](../README.md#quickstart)

## Connect a test trace

Use a Crogent test workspace with the `shop` source described in [Record a test order](integrations.md#record-a-test-order), the [Python SDK](https://github.com/Dhanushgunji/crogent-python#installation) and a configured [Langfuse Python client](https://python.reference.langfuse.com/langfuse). Set `LANGFUSE_TRACE_ID` to an existing test trace for the same action. Use fictional data throughout.

```python
import os
import crogent
from langfuse import get_client

crogent.init(agent="order-desk", api_url=os.environ["CROGENT_API_URL"],
             api_key=os.environ["CROGENT_API_KEY"])
trace_id = os.environ["LANGFUSE_TRACE_ID"]
record_id = crogent.track(
    action="place_order",
    claim="Order ORD-4121 is confirmed.",
    run_id=trace_id,
    checks=[crogent.db_row("shop", "orders", {"ref": "ORD-4121", "status": "confirmed"})],
)
if record_id is None:
    print("Crogent did not acknowledge the run. No score submitted.")
else:
    client = get_client()
    queued = crogent.score_langfuse(client, record_id, trace_id)
    client.flush()
    print("Check the trace in Langfuse." if queued else "Score unavailable. Check the run and trace ID.")
```

## Check the result

1. Inspect the trace scores. A missing order should produce `failed` once verification finishes. A `pending` verification is still running. A database row marked pending fails a check that requires confirmed.
2. After a recheck, call `crogent.score_langfuse(client, record_id, trace_id)` again with the original IDs and flush the client. The adapter reuses the score ID. Avoid repeating the order action.
3. If the adapter returns `False`, check workspace access, the record ID and the matching trace ID. A `True` result means the local client accepted the call. Confirm delivery in Langfuse.

The adapter sends the verdict and identifiers to Langfuse. It omits the customer message and database row. Review what your own tracing instrumentation records separately.
