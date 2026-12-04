"""Run every solver on the test data in problems/data/.

    python3 -m problems            # all problems
    python3 -m problems aoc lc0204 # only modules whose name starts so

For a module `name`, the data is problems/data/<DATA or name>.json:

    {"cases": [{"name": "...", "text": "...",  "expected": ...},
               {"name": "...", "args": [...],  "expected": ...},
               {"name": "...", "kwargs": {...}, "expected": ...},
               {"name": "...", "file": "x.txt", "expected": ...}]}

"text" is passed as solve(text), "args" as solve(*args), "kwargs" as
solve(**kwargs), and "file" as solve(<contents of problems/data/x.txt>).
Each problem prints PASS (every case agrees), FAIL (with the cases that do
not, or that raise), or SKIP (no data file). The exit status is 1 if anything failed.
"""
import importlib
import json
import pkgutil
import sys
from pathlib import Path

HERE = Path(__file__).parent
DATA = HERE / "data"


def solver_modules(prefixes):
    for info in sorted(pkgutil.iter_modules([str(HERE)]), key=lambda m: m.name):
        name = info.name
        if name.startswith("_") or not any(name.startswith(p) for p in prefixes):
            continue
        yield importlib.import_module(f"problems.{name}")


def run_case(mod, case):
    if "text" in case:
        return mod.solve(case["text"])
    if "args" in case:
        return mod.solve(*case["args"])
    if "kwargs" in case:
        return mod.solve(**case["kwargs"])
    return mod.solve((DATA / case["file"]).read_text())


def main(argv):
    prefixes = argv or ["aoc", "lc"]
    failed = 0
    for mod in solver_modules(prefixes):
        name = mod.__name__.split(".")[-1]
        label = f"lesson {mod.LESSON:2d}  {name:28s} {mod.TITLE}"
        path = DATA / f"{getattr(mod, 'DATA', name)}.json"
        if not path.exists():
            print(f"SKIP  {label}  (no {path.name})")
            continue
        cases = json.loads(path.read_text())["cases"]
        bad = []
        for case in cases:
            try:
                got = run_case(mod, case)
            except Exception as e:                  # e.g. arguments in the wrong order
                got = f"{type(e).__name__}: {e}"
            if got != case["expected"]:
                bad.append(f"{case.get('name', '?')}: got {got!r}, expected {case['expected']!r}")
        if bad:
            failed += 1
            print(f"FAIL  {label}  ({len(cases) - len(bad)}/{len(cases)} cases)")
            for line in bad:
                print(f"        {line}")
        else:
            print(f"PASS  {label}  ({len(cases)}/{len(cases)} cases)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
