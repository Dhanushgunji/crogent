<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/crogent-logo-on-dark.svg">
    <img src=".github/assets/crogent-logo.svg" width="192" alt="Crogent">
  </picture>
</p>


<h1 align="center">Did the order go through?</h1>

<p align="center">Crogent checks agent claims against JSON, SQLite and files. Run it locally or block a deployment when the evidence doesn’t match.</p>

<p align="center">
  <a href="https://crogent.codela.in/demo"><strong>Try the live demo</strong></a> ·
  <a href="https://raw.githubusercontent.com/Dhanushgunji/crogent/main/media/crogent.mp4">Watch the 15-second film</a> ·
  <a href="#quickstart">Run locally</a> ·
  <a href="#github-action">GitHub Action</a> ·
  <a href="https://crogent.codela.in/docs/quickstart">Docs</a> ·
  <a href="https://github.com/Dhanushgunji/crogent-python">Python SDK</a> ·
  <a href="https://github.com/Dhanushgunji/crogent-examples">Examples</a>
</p>

<p align="center">
  <a href="https://colab.research.google.com/github/Dhanushgunji/crogent/blob/main/first_check.ipynb"><img alt="Open the order check in Colab" src="https://colab.research.google.com/assets/colab-badge.svg"></a>
  <a href="https://github.com/Dhanushgunji/crogent/actions/workflows/docs.yml"><img alt="Quickstart and documentation checks" src="https://github.com/Dhanushgunji/crogent/actions/workflows/docs.yml/badge.svg?branch=main"></a>
  <a href="https://pypi.org/project/crogent/"><img alt="Crogent on PyPI" src="https://img.shields.io/pypi/v/crogent.svg"></a>
  <a href="https://github.com/marketplace/actions/crogent-verification"><img alt="Crogent Verification on GitHub Marketplace" src="https://img.shields.io/github/v/release/Dhanushgunji/crogent.svg?label=GitHub%20Marketplace&amp;logo=github&amp;color=24292f"></a>
  <a href="https://github.com/Dhanushgunji/crogent/actions/workflows/action.yml"><img alt="Action tests" src="https://github.com/Dhanushgunji/crogent/actions/workflows/action.yml/badge.svg?branch=main"></a>
</p>

## GitHub Action

A checkout test can succeed while the order is still pending. After your test writes `result.json`, add this step to verify the order before deployment.

```yaml
- uses: Dhanushgunji/crogent@v1.0.1
  id: evidence
  with:
    check: json
    path: result.json
    field: order
    equals: '{"ref":"ORD-4121","status":"confirmed"}'
    typed: 'true'
```

This checks the entire `order` object, including its field names. Crogent reads evidence on the runner. No account or API key is required.

| Example run | Decision | Next step |
| --- | --- | --- |
| [Confirmed order](https://github.com/Dhanushgunji/crogent-examples/actions/runs/50610234502) | `passed` · 0 | Runs |
| [Pending order](https://github.com/Dhanushgunji/crogent-examples/actions/runs/50610248901) | `failed` · 1 | Skipped |
| [Missing JSON source](https://github.com/Dhanushgunji/crogent-examples/actions/runs/50610252126) | `error` · 2 | Skipped |

Use the `status` and `exit-code` outputs in a reporting step. The runner needs Bash, Python 3.9+, pip and PyPI access.

[GitHub Marketplace](https://github.com/marketplace/actions/crogent-verification) · [All inputs and outputs](docs/github-action.md) · [Copy a complete workflow](https://github.com/Dhanushgunji/crogent-examples/blob/main/.github/workflows/verify-order.yml)

## Inspect a failed order

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="media/dark-3-failed.webp">
  <img src="media/light-3-failed.webp" width="100%" alt="Demo run 7. The agent confirmed the order, but the database row and receipt are missing and the tracking page returned 404.">
</picture>

In **run #7**, the agent promised delivery in 30 minutes. The order never reached the database. The receipt is missing and the tracking link returns 404. Open the [interactive demo](https://crogent.codela.in/demo) to compare a failed run with a passing one.

## Quickstart

### Run the offline CLI

With Python 3.9+, install the [Crogent CLI and SDK](https://pypi.org/project/crogent/) in a virtual environment and run the built-in demo.

```sh
pip install crogent
crogent demo
```

You'll see the order fail twice and then pass. To check your own SQLite database, replace the sample path and fields below. Crogent reads the database locally and requires every condition to match the same row.

```sh
crogent sqlite shop.db --table orders --where ref=ORD-4121 --where status=confirmed
```

[Check JSON, files or CI exit codes](https://github.com/Dhanushgunji/crogent-python#check-your-own-evidence)

### Preview a Langfuse score

Try the [interactive notebook](https://colab.research.google.com/github/Dhanushgunji/crogent/blob/main/first_check.ipynb) with **Runtime → Run all**, or run the same example locally with Python 3.9+ and Git in a fresh virtual environment. No Crogent account or API keys required.

```sh
git clone --depth 1 https://github.com/Dhanushgunji/crogent.git
cd crogent
pip install crogent
python first_check.py
```

The agent says **“Order ORD-4121 is confirmed.”** Watch what changes as the shop writes the order.

```text
ORD-4121  missing     failed
ORD-4121  pending     failed
ORD-4121  confirmed   passed
Preview  crogent.verification = failed
Preview  crogent.verification = passed
```

[The script](first_check.py) builds a real SDK check, compares the reference and status in a local SQLite table and previews two Langfuse scores with a mock client. It never contacts either service. [Connect a test workspace](docs/integrations.md#record-a-test-order) to run hosted verification.

**Try breaking it.** Change the reference in the `inspect_order` call to `ORD-9999`. All three checks should fail even though another order was confirmed.

If this helped you catch a false confirmation, star this repository or [share a scenario](https://github.com/Dhanushgunji/crogent/issues/new/choose) with fictional data.

## Explore Crogent

| Goal | Where to go |
| --- | --- |
| Add a verification score to an existing trace | [Connect Langfuse](docs/langfuse.md) |
| Check a payment or refund with fictional data | [Try the Stripe and Razorpay examples](https://github.com/Dhanushgunji/crogent-examples/blob/main/examples/payments.py) |
| Connect a Python agent | [Install the SDK](https://github.com/Dhanushgunji/crogent-python#installation) · [Choose an integration](docs/integrations.md) |
| Understand the data flow | [Architecture and verification lifecycle](docs/architecture.md) |

## Reading the outcome

| Result | What to do next |
| --- | --- |
| Passed | Review the matching evidence if a customer still reports a problem. |
| Failed | Compare the original claim with the missing or mismatched record. |
| Pending | Wait for the system to finish processing, then check the same reference. |
| Error | Resolve the evidence source or access problem before drawing conclusions. |
| Unchecked | Add an evidence check before relying on the claim. |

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

Hosted verification is in [early access](https://crogent.codela.in/waitlist). The [SDK](https://github.com/Dhanushgunji/crogent-python) and [examples](https://github.com/Dhanushgunji/crogent-examples) are MIT licensed. This repository contains the quickstart, product documentation and media. The verification service and dashboard source are private.

[Public roadmap](ROADMAP.md) · [Request an integration](https://github.com/Dhanushgunji/crogent/issues/new/choose) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

Built by [CodeLA](https://codela.in). ❤️
