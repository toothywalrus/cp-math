"""Write the trace of the lesson-1 figure (Euclid as tiling a rectangle).

    python3 -m cpmath.euclid_trace 75 27 > trace-75-27.json

The JSON is what the blog's nt-euclid widget draws, one frame per step.
"""
import json
import sys

from cpmath.gcd import euclid_tiling


def main(argv):
    if len(argv) != 2:
        sys.exit("usage: python3 -m cpmath.euclid_trace A B   (A >= B >= 1)")
    a, b = int(argv[0]), int(argv[1])
    trace = euclid_tiling(a, b)
    trace["command"] = f"python3 -m cpmath.euclid_trace {a} {b}"
    trace["ms"] = 2000
    json.dump(trace, sys.stdout, separators=(",", ":"))
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
