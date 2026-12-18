"""Offline checks. Run with the project interpreter."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(*args):
    result = subprocess.run([sys.executable, *args], cwd=ROOT)
    if result.returncode:
        sys.exit(result.returncode)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group()
    for mode in ("quick", "evaluation", "full"):
        modes.add_argument("--" + mode, action="store_true")
    args = parser.parse_args()
    if args.full:
        run("-m", "unittest", "discover", "-s", "tests", "-t", ".")
    elif not args.evaluation:
        run("-m", "unittest", "tests.test_api", "tests.test_retrieval", "tests.test_retrieval_eval")
    run("tools/evaluate_retrieval.py", "--baseline", "evaluations/part5-fts.json")
    run("tools/evaluate_retrieval.py", "--fixture", "tests/fixtures/part5_100.json",
        "--baseline", "evaluations/part5-100.json", "--audit-answers")
