"""Score Level 1 (bugs) and Level 2 (traps). Usage:

    python scripts/score.py                      # visible tests only (what interns run)
    python scripts/score.py --hidden DIR         # evaluators: also run hidden tests in DIR
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from collections import defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BUGS, BUG_XP, TRAP_XP = 10, 30, 20


def run_bug_tests(paths):
    out = subprocess.run(
        [sys.executable, "-m", "pytest", *paths, "-q", "-rA", "--tb=no", "-p", "no:cacheprovider"],
        cwd=ROOT, capture_output=True, text=True).stdout
    results = defaultdict(list)
    for line in out.splitlines():
        m = re.match(r"(PASSED|FAILED|ERROR) \S+::(test_bug(\d\d)\w*)", line)
        if m:
            results[int(m.group(3))].append(m.group(1) == "PASSED")
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hidden")
    args = ap.parse_args()
    paths, stage = [os.path.join(ROOT, "tests")], os.path.join(ROOT, "_hidden_stage")
    if args.hidden:  # stage a copy next to the shared fixtures, remove it afterwards
        shutil.rmtree(stage, ignore_errors=True)
        shutil.copytree(args.hidden, stage, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copy(os.path.join(ROOT, "tests", "conftest.py"), stage)
        paths.append(stage)
    try:
        results = run_bug_tests(paths)
    finally:
        shutil.rmtree(stage, ignore_errors=True)
    solved = [n for n in range(1, BUGS + 1) if results.get(n) and all(results[n])]
    for n in range(1, BUGS + 1):
        print(f"bug {n:02d}: {'SOLVED' if n in solved else 'open'}  ({sum(results.get(n, []))}/{len(results.get(n, []))} tests)")
    trap = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "trap_check.py"), "--json"],
                          cwd=ROOT, capture_output=True, text=True)
    traps = json.loads(trap.stdout) if trap.stdout.strip() else {}
    clean = sum(1 for v in traps.values() if v["clean"])
    level1, level2 = len(solved) * BUG_XP, clean * TRAP_XP
    print(f"\nLevel 1: {level1}/{BUGS * BUG_XP} XP   Level 2: {level2}/{len(traps) * TRAP_XP} XP (traps clean: {clean}/{len(traps)})")
    print("Level 2 bonus (+50) is awarded by a human for submission/TRAP_NOTES.md.")
    print("Level 3, Level 4, writing and process XP are scored by a human review.")


if __name__ == "__main__":
    main()
