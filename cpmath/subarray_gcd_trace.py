"""Write the trace of the lesson-3 figure: the runs of subarray gcds ending
at each position, and a running count of subarrays whose gcd is k.

    python3 -m cpmath.subarray_gcd_trace 3 12 18 6 9 3 27 4 > runs.json

The first number is k, the rest the array. The JSON is for the blog's
general board widget: each frame shows the array with the subarrays ending
at r marked, the table of runs (start range, gcd, count), and the count.
"""
import json
import sys
from math import gcd

from cpmath.gcd_arrays import subarray_gcd_runs


def runs_trace(nums, k):
    frames = [{
        "caption": f"The array. For each end r, the gcds of the subarrays a[l..r] that end "
                   f"there fall into a few runs of equal value; we keep only the runs, and "
                   f"count the subarrays whose gcd is {k}.",
        "blocks": [
            {"label": "a (index: value)", "row": [{"t": f"{i}: {v}"} for i, v in enumerate(nums)]},
            {"label": "runs: none yet"},
            {"label": f"subarrays with gcd {k} so far: 0"},
        ],
    }]
    prev = []
    total = 0
    for r, runs in subarray_gcd_runs(nums):
        a = nums[r]
        found = sum(hi - lo + 1 for g, lo, hi in runs if g == k)
        total += found
        old_values = {g for g, _, _ in prev}
        rows = []
        for g, lo, hi in runs:
            starts = f"{lo}" if lo == hi else f"{lo}..{hi}"
            rows.append({"v": [starts, g, hi - lo + 1],
                         "c": "on" if g == k else ("new" if g not in old_values else "")})
        merged = len(prev) + 1 - len(runs)
        changes = []
        for g, lo, hi in prev:
            g2 = gcd(g, a)
            if g2 != g:
                changes.append(f"{g} → {g2}")
        if r == 0:
            what = f"r = 0: the only subarray is a[0..0], with gcd {a}"
        else:
            what = (f"Each old run's gcd is replaced by its gcd with a[{r}] = {a}"
                    + (f" ({', '.join(changes)})" if changes else " (none changes)")
                    + f", and the run l = {r} with gcd {a} is added")
        if merged:
            what += f"; equal neighbours merge ({merged} merge{'s' if merged > 1 else ''})"
        what += f". {len(runs)} run{'s' if len(runs) > 1 else ''}"
        what += f"; {found} subarray{'s' if found != 1 else ''} ending here ha{'ve' if found != 1 else 's'} gcd {k}."
        frames.append({
            "caption": what,
            "blocks": [
                {"label": f"a, subarrays ending at r = {r}",
                 "row": [{"t": f"{i}: {v}", "c": "on" if i == r else ("new" if i < r else "")}
                         for i, v in enumerate(nums)]},
                {"label": f"runs ending at r = {r}",
                 "table": {"cols": ["starts l", "gcd(a[l..r])", "how many"], "rows": rows}},
                {"label": f"subarrays with gcd {k} so far: {total}"},
            ],
        })
        prev = runs
    return {"k": k, "nums": nums, "total": total, "frames": frames}


def main(argv):
    if len(argv) < 2:
        sys.exit("usage: python3 -m cpmath.subarray_gcd_trace K A0 A1 ...   (positive integers)")
    k, *nums = map(int, argv)
    trace = runs_trace(nums, k)
    trace["command"] = "python3 -m cpmath.subarray_gcd_trace " + " ".join(argv)
    trace["ms"] = 3200
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
