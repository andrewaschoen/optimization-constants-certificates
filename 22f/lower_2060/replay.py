#!/usr/bin/env python3
"""Replay the 128-root enclosure with one single-threaded process per active root."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import os
from pathlib import Path
import platform
from queue import Empty, SimpleQueue
import re
import subprocess
import time


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=int, choices=range(2052, 2201))
    parser.add_argument("--jobs", type=int, choices=range(1, 7), default=2,
                        help="Studio maximum is 2. Use 6 on the Mac mini when allocated.")
    parser.add_argument("--roots", nargs="+", type=int, default=None)
    parser.add_argument("--nodes", type=int, default=8_000_000,
                        help="node budget per root or dyadic piece")
    parser.add_argument("--seconds", type=int, default=1800,
                        help="CPU time budget in seconds per root or dyadic piece")
    parser.add_argument("--stagger", type=float, default=30,
                        help="seconds between initial worker launches")
    parser.add_argument("--split-hard", type=int, choices=(1, 2, 4, 8), default=1,
                        help="split roots 30–35 and 61–66 into this many independent dyadic pieces")
    parser.add_argument("--refine-roots", nargs="+", type=int,
                        help="use this list instead of the default roots for dyadic splitting")
    parser.add_argument("--logs", type=Path, help="new directory for the build and logs")
    args = parser.parse_args()
    if min(args.nodes, args.seconds) <= 0 or args.stagger < 0:
        parser.error("budgets must be positive and the stagger must be nonnegative")
    available = os.environ.get("MINI_THREADS")
    if available is not None and args.jobs > int(available):
        parser.error("jobs exceed the Mac mini worker allocation")
    studio = (platform.system() == "Darwin" and
              subprocess.check_output(["sysctl", "-n", "hw.model"], text=True).strip()
              == "Mac17,14")
    if studio:
        if args.jobs > 2:
            parser.error("the Mac Studio is limited to two workers")
        if args.jobs > 1 and args.stagger < 30:
            parser.error("stagger Studio worker launches by at least 30 seconds")
    here = Path(__file__).resolve().parent
    priority = [31, 32, 33, 34, 30, 35, 62, 63, 64, 65, 66, 61]
    roots = args.roots if args.roots is not None else priority + [
        i for i in range(128) if i not in priority]
    refine = args.refine_roots if args.refine_roots is not None else priority
    for chosen in (roots, refine):
        if len(chosen) != len(set(chosen)) or any(i < 0 or i >= 128 for i in chosen):
            parser.error("roots must be distinct and between 0 and 127")
    logs = (args.logs or here / f"replay-{args.target}-{time.time_ns()}").resolve()
    logs.mkdir()
    print(f"Target {args.target}/1000; logs {logs}", flush=True)
    binary = logs / "verify"
    subprocess.run(
        ["nice", "-n", "19", "clang++", "-std=c++17", "-O3", "-fno-fast-math",
         "-ffp-contract=off", "-Wall", "-Werror=return-type", "main.cpp", "-o", str(binary)],
        cwd=here, check=True,
    )

    def check(root, parts, part):
        n = 128*parts
        i = root*parts+part
        name = f"{root:03d}" if parts == 1 else f"{root:03d}-{part+1}-of-{parts}"
        proc = subprocess.run(
            ["nice", "-n", "19", str(binary), str(args.target), "tree", str(n),
             str(i), str(i+1), str(args.nodes), str(args.seconds)],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
        )
        (logs / f"idx_{name}.log").write_text(proc.stdout)
        line = re.search(
            rf"^interval {i} \[(\S+),(\S+)\]\s+CLEAR nodes (\d+) fails 0 depth \d+ cpu (\S+) leaves ([0-9 ]+)$",
            proc.stdout, re.MULTILINE,
        )
        passed = (proc.returncode == 0 and line is not None and
                  f"cover N={n} [{i},{i+1}) passed 1 / 1" in proc.stdout and
                  f"Target {args.target}/1000\n" in proc.stdout)
        if passed:
            nodes = int(line[3])
            leaves = list(map(int, line[5].split()))
            if (float(line[1]) == i/n and float(line[2]) == (i+1)/n and
                    len(leaves) == 23 and 2*sum(leaves) == nodes+1):
                return name, (nodes, sum(leaves), leaves[-1], float(line[4]))
        return name, (0, 0, 0, 0)

    results = {}
    queue = SimpleQueue()
    splits = {root: args.split_hard if root in refine else 1 for root in roots}
    for part in range(args.split_hard):
        for root in roots:
            if part < splits[root]:
                queue.put((root, splits[root], part))
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        def worker(delay):
            time.sleep(delay)
            completed = {}
            while True:
                try:
                    root, parts, part = queue.get_nowait()
                except Empty:
                    return completed
                name, result = check(root, parts, part)
                nodes, leaves, new, seconds = result
                print(f"{name} {'CLEAR' if nodes else 'OPEN'} {nodes} nodes "
                      f"{leaves} leaves {new} new {seconds:.3f}s", flush=True)
                completed[root, part] = result

        pending = [pool.submit(worker, i*args.stagger)
                   for i in range(min(args.jobs, sum(splits.values())))]
        for future in as_completed(pending):
            results.update(future.result())
    missed = [root for root in sorted(roots) if any(
        results.get((root, part), (0,))[0] == 0 for part in range(splits[root]))]
    nodes, leaves, new, seconds = map(sum, zip(*results.values()))
    scope = "ALL ROOTS" if len(roots) == 128 else "SELECTED ROOTS"
    print(f"{scope}: {len(roots)-len(missed)}/{len(roots)} CLEAR, "
          f"{nodes} nodes, {leaves} leaves, {new} new, {seconds:.3f}s CPU, "
          f"open roots {missed}", flush=True)
    return 1 if missed else 0


if __name__ == "__main__":
    raise SystemExit(main())
