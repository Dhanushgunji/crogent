# Integrations

Use the [GitHub Action](github-action.md) to verify a local artifact before the next CI/CD step.

| Claim | SDK helper | Evidence to compare |
| --- | --- | --- |
| Order confirmed | `db_row` | Order reference and status |
| Booking saved | `record_matches` | Booking ID, dates and confirmation state |
| Receipt created | `file_exists` | Receipt path under the configured root |
| Tracking works | `url_ok`, `json_field` | Response status or a specific response field |
| Stripe payment or refund completed | `stripe_payment`, `stripe_refund` | Provider ID, currency, amount and state |
| Razorpay test transaction completed | `razorpay_payment`, `razorpay_refund` | Test Mode records and the original payment ID |

## Record a test order

Install the [Python SDK](https://pypi.org/project/crogent/) with `pip install crogent`. Use a test workspace with the named source `shop` and an `orders` table containing `ref` and `status`. Supply the workspace URL and key through your environment. Keep provider credentials on the verification server.

```python
import os
import crogent

crogent.init(
    agent="order-desk",
    api_url=os.environ["CROGENT_API_URL"],
    api_key=os.environ["CROGENT_API_KEY"],
)
run_id = crogent.track(
    action="place_order",
    claim="Order ORD-4121 is confirmed.",
    claimed_success=True,
    checks=[crogent.db_row("shop", "orders", {"ref": "ORD-4121", "status": "confirmed"})],
)
if run_id is not None:
    print(crogent.get_run(run_id))
```

If delivery is unconfirmed, `track` returns `None`. If a run is pending, look it up again later. The [offline examples](https://github.com/Dhanushgunji/crogent-examples) work without a workspace.

## Payments and refunds

Use integer minor units. For example, $100 USD is 10,000 cents. Link a refund to the original payment whenever possible. The examples use fictional records. A successful local example does not establish that your provider connection is working.

[Check reference](https://crogent.codela.in/docs/checks) · [SDK guide](https://github.com/Dhanushgunji/crogent-python/blob/main/docs/guide.md)
