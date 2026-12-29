#!/usr/bin/env python3
"""Replay all 111 roots, or selected roots.
Usage: python3 -B replay.py [workers] [--roots KEY ...]
Each root is checked at the threshold of its recorded successful run.
"""
import argparse, ast, hashlib, json, os, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from compression import zstd

here = Path(__file__).resolve().parent
os.chdir(here)

def load_functions(filename, function_name):
    tree = ast.parse(Path(filename).read_text())
    allowed = ("rows", "load_lib", "make_challenges", "make_full_challenges")
    body = []
    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            body.append(node)
        elif isinstance(node, ast.FunctionDef) and node.name in allowed:
            body.append(node)
        elif isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id in ("LIB", "JOBS") for t in node.targets):
            body.append(node)
    ns = {"__name__": "replay_helpers"}
    exec(compile(ast.Module(body=body, type_ignores=[]), filename, "exec"), ns)
    return ns[function_name]

def sha(data):
    return hashlib.sha256(data).hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("workers", nargs="?", type=int, default=4)
    ap.add_argument("--roots", nargs="+")
    ap.add_argument("--time", type=int, default=7200, help="per-root time limit in seconds")
    a = ap.parse_args()
    if a.workers < 1:
        ap.error("workers must be positive")
    manifest = json.loads((here.parent / "roots.json").read_text())
    roots = manifest["roots"]
    if a.roots:
        unknown = set(a.roots) - {r["key"] for r in roots}
        if unknown:
            ap.error("unknown roots: " + ", ".join(sorted(unknown)))
        roots = [r for r in roots if r["key"] in a.roots]

    grid = {}
    cells = set()
    for line in Path("grid").read_text().splitlines():
        if not line.strip():
            continue
        k, m1, m2, l, r, x, y, q, h = line.split()
        assert k not in grid
        grid[k] = [m1, m2, l, r, x, y, h]
        for i in range(int(l), int(r)):
            for j in range(int(x), int(y)):
                assert (i, j) not in cells
                cells.add((i, j))
    assert len(grid) == 111 and set(grid) == {r["key"] for r in manifest["roots"]}
    assert cells == {(i, j) for i in range(20) for j in range(-27, 27)}
    print("Grid coverage verified: 111 roots", flush=True)

    binary = Path(os.environ.get("CHECK_BIN", str(here / "check_bin"))).resolve()
    if os.environ.get("NO_COMPILE") != "1":
        subprocess.run(["sh", "build.sh", str(binary)], check=True)

    helpers = {
        "initial": load_functions("run_all.py", "make_challenges"),
        "expanded": load_functions("retry_failed_full_lib.py", "make_full_challenges"),
    }
    challenges = {r["key"]: helpers[r["mode"]](r["key"]) for r in roots}
    out = here / "replay-out"
    out.mkdir(exist_ok=True)

    def run(r):
        k = r["key"]
        t = r["threshold"]
        assert t >= 244475
        comp = (here / "cert" / (k + ".zst")).read_bytes()
        assert sha(comp) == r["compressed_sha256"], k
        raw = zstd.decompress(comp)
        assert sha(raw) == r["raw_sha256"], k
        env = os.environ.copy()
        for name in ("EFFORT", "SPAN", "LIMIT"):
            env.pop(name, None)
        env["SECONDS13"] = str(a.time)
        start = time.monotonic()
        with tempfile.TemporaryDirectory(prefix="13a_replay_") as td:
            os.symlink(here / "points", Path(td) / "points")
            (Path(td) / "challenges").write_text(challenges[k])
            p = subprocess.run([str(binary), *grid[k], str(t)], input=raw, cwd=td,
                               env=env, capture_output=True, timeout=a.time + 120)
        stdout = p.stdout.decode("utf-8", "replace")
        stderr = p.stderr.decode("utf-8", "replace")
        suffix = ("\nSTDERR:\n" + stderr) if stderr else ""
        (out / (k + ".log")).write_text(stdout + suffix)
        lines = stdout.splitlines()
        ok = (p.returncode == 0 and ("INDEPENDENT ADAPTIVE ACCEPTED %d/1000000" % t) in lines
              and any(l.startswith("PASS ") for l in lines) and not stderr.strip())
        return k, ok, p.returncode, time.monotonic() - start

    failed = []
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        futures = [ex.submit(run, r) for r in roots]
        for n, fut in enumerate(as_completed(futures), 1):
            k, ok, rc, elapsed = fut.result()
            if not ok:
                failed.append(k)
            print("[%d/%d] %s %s rc=%d %.2fs" % (n, len(roots), k, "PASS" if ok else "FAIL", rc, elapsed), flush=True)
    print("=== %d/%d PASSED; failed: %s ===" % (len(roots)-len(failed), len(roots), failed), flush=True)
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())

