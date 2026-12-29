import os
from pathlib import Path
import sys

# Python runs in isolated mode. Import only the packaged analyzer.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import evaluate  # noqa: E402


def main():
    root = Path(os.environ["GITHUB_WORKSPACE"]).resolve(strict=True)
    relative = Path(os.environ["REPORT"])
    if relative.is_absolute() or ".." in relative.parts or relative.suffix != ".json":
        raise ValueError
    path = (root / relative).resolve(strict=True)
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError
    with path.open("rb") as handle:
        raw = handle.read(1048577)
    if len(raw) > 1048576:
        raise ValueError
    output, summary, passed = evaluate(raw, float(os.environ["MINIMUM"]))
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
        for key, value in output.items():
            print(f"{key}={value}", file=f)
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
        print("\n".join(summary), file=f)
    print("Check passed." if passed else "::error::Policy not met. See the job summary.")
    return 0 if passed else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        print("::error::Cannot process input. Check the local JSON file, schema and threshold.")
        sys.exit(2)
