#!/usr/bin/env python3
"""Replay the complete 128-root enclosure using at most two single-threaded jobs."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import re
import subprocess
import time


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=int, choices=range(2052, 2201))
    parser.add_argument("--jobs", type=int, choices=(1, 2), default=2)
    parser.add_argument("--roots", nargs="+", type=int, default=None)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    roots = args.roots if args.roots is not None else list(range(62, 67)) + [61] + [
        i for i in range(128) if not 61 <= i <= 66
    ]
    if len(roots) != len(set(roots)) or any(i < 0 or i >= 128 for i in roots):
        parser.error("roots must be distinct and between 0 and 127")
    logs = here / f"replay-{args.target}-{time.time_ns()}"
    logs.mkdir()
    print(f"Target {args.target}/1000; logs {logs}", flush=True)
    binary = logs / "verify"
    subprocess.run(
        ["nice", "-n", "19", "clang++", "-std=c++17", "-O3", "-fno-fast-math",
         "-ffp-contract=off", "-Wall", "-Werror=return-type", "main.cpp", "-o", str(binary)],
        cwd=here, check=True,
    )

    def check(i):
        proc = subprocess.run(
            ["nice", "-n", "19", str(binary), str(args.target), "tree", "128",
             str(i), str(i+1), "8000000", "1800"],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
        )
        (logs / f"idx_{i:03d}.log").write_text(proc.stdout)
        line = re.search(
            rf"^interval {i} \S+\s+CLEAR nodes (\d+) fails 0 depth \d+ cpu \S+ leaves ([0-9 ]+)$",
            proc.stdout, re.MULTILINE,
        )
        passed = (proc.returncode == 0 and line is not None and
                  f"cover N=128 [{i},{i+1}) passed 1 / 1" in proc.stdout)
        if passed:
            nodes = int(line[1])
            leaves = sum(map(int, line[2].split()))
            if 2*leaves == nodes+1:
                return i, nodes, leaves
        return i, 0, 0

    results = {}
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        pending = [pool.submit(check, roots[0])]
        if args.jobs == 2 and len(roots) > 1:
            time.sleep(30)
        pending.extend(pool.submit(check, i) for i in roots[1:])
        for future in as_completed(pending):
            i, nodes, leaves = future.result()
            results[i] = (nodes, leaves)
            print(f"{i:03d} {'CLEAR' if nodes else 'OPEN'} {nodes} nodes",
                  flush=True)
    missed = [i for i, (nodes, _) in sorted(results.items()) if nodes == 0]
    nodes = sum(n for n, _ in results.values())
    leaves = sum(m for _, m in results.values())
    scope = "COMPLETE COVER" if len(results) == 128 else "PARTIAL COVER"
    print(f"{scope}: {len(results)-len(missed)}/{len(results)} CLEAR, "
          f"{nodes} nodes, {leaves} leaves, open roots {missed}", flush=True)
    return 1 if missed else 0


if __name__ == "__main__":
    raise SystemExit(main())
