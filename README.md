<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/crogent-logo-on-dark.svg">
    <img src=".github/assets/crogent-logo.svg" width="192" alt="Crogent">
  </picture>
</p>


<h1 align="center">Did the order go through?</h1>

<p align="center">Crogent checks what an agent told a customer against what happened in your systems.</p>

<p align="center">
  <a href="https://crogent.codela.in/demo"><strong>Try the live demo</strong></a> ·
  <a href="https://raw.githubusercontent.com/Dhanushgunji/crogent/main/media/crogent.mp4">Watch the 15-second film</a> ·
  <a href="#quickstart">Quickstart</a> ·
  <a href="docs/integrations.md">Integrations</a> ·
  <a href="https://crogent.codela.in/docs/quickstart">Docs</a> ·
  <a href="https://github.com/Dhanushgunji/crogent-python">Python SDK</a> ·
  <a href="https://github.com/Dhanushgunji/crogent-examples">Examples</a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="media/dark-3-failed.webp">
  <img src="media/light-3-failed.webp" width="100%" alt="Demo run 7. The agent confirmed the order, but the database row and receipt are missing and the tracking page returned 404.">
</picture>

In **run #7**, the agent promised delivery in 30 minutes. The order never reached the database. The receipt is missing and the tracking link returns 404. Open the [interactive demo](https://crogent.codela.in/demo) to compare a failed run with a passing one.

## Start here

| Goal | Where to go |
| --- | --- |
| See a missing order become a confirmed one | [Run the SQLite walkthrough offline](https://github.com/Dhanushgunji/crogent-examples#try-it-locally) |
| Check a payment or refund with fictional data | [Try the Stripe and Razorpay examples](https://github.com/Dhanushgunji/crogent-examples/blob/main/examples/payments.py) |
| Connect a Python agent | [Install the SDK](https://github.com/Dhanushgunji/crogent-python#installation) · [Choose an integration](docs/integrations.md) |
| Understand the data flow | [Architecture and verification lifecycle](docs/architecture.md) |

## Quickstart

Install the Python SDK with Python 3.9+ and Git.

```sh
python -m pip install git+https://github.com/Dhanushgunji/crogent-python.git
```

Define the evidence you expect to find. This example runs locally.

```python
import crogent

order = crogent.db_row("shop", "orders", {"ref": "ORD-4121", "status": "confirmed"})
print(order)
```

This builds a check definition. To run it, [connect a workspace](docs/integrations.md) with a configured data source. Matching the status as well as the reference catches an order that exists but is still pending.

## Reading the outcome

| Result | What to do next |
| --- | --- |
| Passed | Review the matching evidence if a customer still reports a problem. |
| Failed | Compare the original claim with the missing or mismatched record. |
| Pending | Wait for the system to finish processing, then check the same reference. |
| Error | Resolve the evidence source or access problem before drawing conclusions. |

## Follow a failure

<details>
<summary><strong>Inspect the alert history</strong></summary>

The alert log preserves delivery history. Open the linked run to examine the evidence.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="media/dark-4-alert.webp">
  <img src="media/light-4-alert.webp" width="100%" alt="Alert history for failed sample orders">
</picture>
</details>

<details>
<summary><strong>Check again after the record arrives</strong></summary>

Run #3 now passes. Rechecking reads the evidence again without placing a second order.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="media/dark-5-recheck.webp">
  <img src="media/light-5-recheck.webp" width="100%" alt="A rechecked order passes its database, file and tracking checks">
</picture>
</details>

## Project status

Hosted verification is in [early access](https://crogent.codela.in/waitlist). The [SDK](https://github.com/Dhanushgunji/crogent-python) and [examples](https://github.com/Dhanushgunji/crogent-examples) are MIT licensed. This repository contains product documentation, media and community discussions through issues. The verification service and dashboard source are private.

[Public roadmap](ROADMAP.md) · [Request an integration](https://github.com/Dhanushgunji/crogent/issues/new/choose) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

Built by [CodeLA](https://codela.in). ❤️
