# Crogent for GitHub Actions

<a href="https://github.com/marketplace/actions/crogent-verification"><img alt="Crogent Verification on GitHub Marketplace" src="https://img.shields.io/github/v/release/Dhanushgunji/crogent.svg?label=GitHub%20Marketplace&amp;logo=github&amp;color=24292f"></a>

Check a test result before publishing an artifact or deploying a service. The action runs the [Crogent CLI](https://pypi.org/project/crogent/) locally on the runner. No hosted workspace, model key or write permission is required.

## First run

Save this as `.github/workflows/verify.yml`. Change `confirmed` to `pending` in the **producer** step to see the last step skipped.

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
      - uses: Dhanushgunji/crogent@v1.0.1
        id: evidence
        with:
          check: json
          path: result.json
          field: order
          equals: '{"ref":"ORD-4121","status":"confirmed"}'
          typed: 'true'
      - run: echo "Ready for the next stage"
```

Replace the producer with your test or an artifact download. Use checkout first for files stored in your repository. For a separate deployment job, set `needs: verify` and keep the default success condition. To block merges, choose this job as a required check in your branch rules.

## Other checks

```yaml
- uses: Dhanushgunji/crogent@v1.0.1
  with:
    check: sqlite
    path: build/shop.db
    table: orders
    where: |
      ref=ORD-4121
      status=confirmed
- uses: Dhanushgunji/crogent@v1.0.1
  with:
    check: file
    path: build/receipts/ORD-4121.pdf
```

| Input | Meaning |
| --- | --- |
| `check`, `path` | Required. Use `json`, `sqlite` or `file` and a path inside the workspace, relative to its root. |
| `field`, `equals` | Required for JSON. Dotted field with zero-based array positions, e.g. `payments.0.id`. Expected values default to strings. |
| `typed` | Set to `'true'` to parse `equals` as JSON. Object comparisons require exactly the same fields. Use `equals: '""'` for an empty string with typed mode. |
| `table`, `where` | Required for SQLite. Use simple identifiers. List one `column=value` per line. All conditions must match the same row in the read-only database. |

## Decisions

| `status` | `exit-code` output | Step outcome |
| --- | --- | --- |
| `passed` | `0` | Success |
| `failed` | `1` | Failure. No matching row, wrong or absent JSON value, or missing regular file. |
| `error` | `2` | Failure. Check the configuration, CLI installation or JSON/SQLite source. |

Use `${{ steps.evidence.outputs.status }}` and `${{ steps.evidence.outputs.exit-code }}` in a follow-up step with `if: always()` to report failures. Keep deployment steps on their default success condition. Infrastructure failures can leave outputs empty.

The runner needs Bash, Python 3.9+ as `python`, pip and PyPI connectivity. The action installs a hash-pinned wheel in a temporary directory. It does not upload evidence. Use trusted artifacts and independent expected values. A file check only verifies existence, and a saved record only proves what was recorded. Keep secrets out of workflow inputs. For immutable builds, pin the action to a reviewed full commit SHA.

[Run the three scenarios](https://github.com/Dhanushgunji/crogent-examples/blob/main/.github/workflows/verify-order.yml) · [Inspect the action](../action.yml)
