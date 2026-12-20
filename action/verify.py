"""Composite action entry point. Never print caller inputs or evidence."""
import contextlib
import io
import os
from pathlib import Path
import subprocess
import sys
import tempfile


class InputError(Exception):
    pass


def arguments(env):
    kind = env["CHECK_TYPE"]
    if kind not in ("file", "sqlite", "json"):
        raise InputError("Choose file, sqlite or json.")
    root = Path(env["GITHUB_WORKSPACE"]).resolve(strict=True)
    raw = env["CHECK_PATH"]
    if not raw.strip() or Path(raw).anchor:
        raise InputError("Use a workspace-relative evidence path.")
    path = (root / raw).resolve()
    if path == root or root not in path.parents:
        raise InputError("Evidence must be inside the workspace.")
    args = [kind, str(path), "--json"]
    field, expected = env.get("CHECK_FIELD", ""), env.get("CHECK_EQUALS", "")
    typed = env.get("CHECK_TYPED", "false").lower()
    table, where = env.get("CHECK_TABLE", ""), env.get("CHECK_WHERE", "")
    if typed not in ("true", "false"):
        raise InputError("Set typed to true or false.")
    if kind != "json" and (field or expected or typed == "true"):
        raise InputError("Only json accepts field, equals or typed.")
    if kind != "sqlite" and (table or where):
        raise InputError("Only sqlite accepts table or where.")
    if kind == "json":
        if not field.strip() or not expected:
            raise InputError("JSON requires field and equals. For empty strings use typed JSON.")
        args.extend(["--field=" + field, "--equals=" + expected])
        if typed == "true":
            args.append("--typed")
    if kind == "sqlite":
        conditions = [line.strip() for line in where.splitlines() if line.strip()]
        if not table or not conditions or any("=" not in line for line in conditions):
            raise InputError("SQLite needs table and one column=value condition per line.")
        args.append("--table=" + table)
        args.extend("--where=" + condition for condition in conditions)
    return args


def run_cli(args):
    with tempfile.TemporaryDirectory() as folder:
        subprocess.run([
            sys.executable, "-I", "-m", "pip", "--isolated", "install",
            "--disable-pip-version-check", "--no-input", "--no-deps",
            "--only-binary=:all:", "--require-hashes", "--target", folder,
            "-r", str(Path(__file__).with_name("requirements.txt")),
        ], check=True, cwd=folder, timeout=120, capture_output=True)
        sys.path.insert(0, folder)
        from crogent.cli import main
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return main(args)


def evaluate(env):
    try:
        code = run_cli(arguments(env))
        if code == 0:
            return 0, "Evidence matched."
        if code == 1:
            return 1, "Evidence did not match. Check the artifact and expected conditions."
        return 2, "Cannot verify. Check the source, format, permissions and check settings."
    except InputError as exc:
        return 2, str(exc)
    except subprocess.SubprocessError:
        return 2, "Cannot install the pinned Crogent wheel. Check Python, pip and PyPI access."
    except (OSError, RuntimeError, ValueError, ImportError, SystemExit):
        return 2, "Verification could not run. Check the Python environment and evidence path."


if __name__ == "__main__":
    code, message = evaluate(os.environ)
    status = ("passed", "failed", "error")[code]
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf8") as out:
        print(f"status={status}\nexit_code={code}", file=out)
    print(("::error::" if code else "") + f"Crogent {status} — {message}")
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf8") as out:
        print(f"### Crogent · {status}\n\n{message} (code {code})", file=out)
