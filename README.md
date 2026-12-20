# Crogent Verification

**Check what your application actually saved before you deploy.** A checkout test can return success while the order is still pending. Crogent checks the record on your runner and blocks the next step if the evidence is missing or wrong.

[Setup guide](https://crogent.codela.in/docs/github-action) · [Example workflow](https://github.com/Dhanushgunji/crogent-examples/blob/main/.github/workflows/verify-order.yml) · [Action tests](https://github.com/Dhanushgunji/crogent/actions/workflows/action.yml)

## Try it in one workflow

Save this as `.github/workflows/verify.yml`. No Crogent account, API key or write permission is required.

```yaml
name: Verify order
on: [push, pull_request]
permissions:
  contents: read
jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - name: Produce a sample record
        run: |
          echo '{"order":{"ref":"ORD-4121","status":"confirmed"}}' > result.json
      - uses: Dhanushgunji/crogent@v1
        id: evidence
        with:
          check: json
          path: result.json
          field: order
          equals: '{"ref":"ORD-4121","status":"confirmed"}'
          typed: 'true'
      - run: echo "Ready for the next stage"
```

Change only the producer’s status to `pending`. The verification step fails and GitHub skips the next step. Replace the sample producer with your own test or artifact download. For a separate deployment job, add `needs: verify` and keep the default success condition.

## Inspect a database or receipt

Add these steps after your application writes its files. SQLite opens read-only. Both conditions must match the same row.

```yaml
- uses: Dhanushgunji/crogent@v1
  with:
    check: sqlite
    path: build/shop.db
    table: orders
    where: |
      ref=ORD-4121
      status=confirmed
- uses: Dhanushgunji/crogent@v1
  with:
    check: file
    path: build/receipts/ORD-4121.pdf
```

## Inputs

| Check | Required inputs | How it works |
| --- | --- | --- |
| All | `check`, `path` | Choose `json`, `sqlite` or `file`. Paths are relative to the workspace and must stay inside it. |
| JSON | `field`, `equals` | Use a dotted field such as `orders.0.status`. Values default to strings. Set `typed: 'true'` for JSON literals. Objects must match exactly. |
| SQLite | `table`, `where` | Use simple identifiers and one `column=value` condition per line. |
| File | No additional inputs | Checks that a regular file exists. Its contents are not inspected. |

## Read the result

The job summary records the decision. These links show actual runs of the example workflow.

| Output `status` | Output `exit-code` | What happens |
| --- | --- | --- |
| [passed](https://github.com/Dhanushgunji/crogent-examples/actions/runs/50610234502) | `0` | Evidence matches. The next step runs. |
| [failed](https://github.com/Dhanushgunji/crogent-examples/actions/runs/50610248901) | `1` | A value differs, a row is absent or a required file is missing. The step fails. |
| [error](https://github.com/Dhanushgunji/crogent-examples/actions/runs/50610252126) | `2` | Verification could not run. Check the source, settings or installation. The step fails. |

Use `${{ steps.evidence.outputs.status }}` in a reporting step with `if: always()` to read the decision after a failure. Runner failures can leave outputs empty.

## Runner requirements

Tested on GitHub-hosted Linux and Windows runners with Python 3.12. Requires Bash, Python 3.9+ available as `python`, pip and access to PyPI. The action installs a hash-pinned [Crogent CLI](https://pypi.org/project/crogent/0.7.0/) wheel in a temporary directory. Evidence stays on your runner.

Use trusted artifacts and independent expected values. Keep secrets out of workflow inputs. A saved snapshot only proves what was recorded at the time.

[Documentation](https://crogent.codela.in/docs/github-action) · [Report an issue](https://github.com/Dhanushgunji/crogent/issues) · [Private security reports](https://github.com/Dhanushgunji/crogent/security/advisories/new)

Built by [CodeLA](https://codela.in). ❤️
