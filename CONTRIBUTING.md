# Contributing

Open an issue here for product feedback, integration requests or a reproducible demo problem. For documentation improvements, send a focused pull request and check the links and any commands you changed.

Send Python client changes to [crogent-python](https://github.com/Dhanushgunji/crogent-python) and runnable examples to [crogent-examples](https://github.com/Dhanushgunji/crogent-examples).

Use invented references and remove credentials, workspace identifiers and personal information. Report sensitive findings through [private security reporting](SECURITY.md).

## First contributions

- Reproduce the [quickstart](README.md#quickstart) on your operating system. If a command fails, include your Python version and sanitized output in your fix.
- Add a troubleshooting case to the [Langfuse guide](docs/langfuse.md) with a reproducible symptom and a tested resolution.
- Suggest a failure case with the agent claim, expected evidence and what the system actually stored.

## Before sending a change

Run these commands from the repository root in a fresh virtual environment with Python 3.9+ and Git.

```sh
python -m pip install -r requirements.txt
python .github/check_docs.py
python first_check.py
python .github/notebook.py --check
```

Edit the example in `first_check.py` and the notebook prose in `.github/notebook.py`. Run `python .github/notebook.py` to regenerate the notebook. The check runs its Python cells with the installed SDK and tests both the expected order and a wrong reference.
