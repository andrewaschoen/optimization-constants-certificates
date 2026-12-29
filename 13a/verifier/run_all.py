import hashlib, json, os, re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from zipfile import ZipFile
from compression import zstd

THRESHOLD = int(sys.argv[1]) if len(sys.argv) > 1 else 244550
WORKERS = int(sys.argv[2]) if len(sys.argv) > 2 else 10
SECONDS13 = int(sys.argv[3]) if len(sys.argv) > 3 else 1800

DIGESTS = {
    "A": "e147a234df6b49731fe3966cd7641ab64841a98c952d238eb9fae7fbb0dd6bb8",
    "B": "7ca2e5cc0a023d3f9ee53d10c5efed64cd11b2d9bd71de33704e734a49aa7562",
}

def sha256_file(p: Path) -> str:
    with open(p, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def rows(p: Path):
    return [l.split() for l in p.read_text().splitlines() if l.strip()]

def load_lib():
    w = []
    for s in Path("xp.h").read_text().splitlines():
        if not s.startswith("{{"):
            continue
        v = list(map(int, re.findall(r"-?\d+", s.split("//")[0])))
        w.append([len(v) // 2] + v)
    assert len(w) == 128, len(w)
    w.extend([list(map(int, row)) for row in rows(Path("p5"))])
    return w

LIB = load_lib()
JOBS = rows(Path("jobs"))

def make_challenges(key: str) -> str:
    order = []
    for r in JOBS:
        k, i, pr, q, a, b, jj = r
        if k == key and jj != "-":
            order.extend(map(int, jj.split(",")))
    order.extend([141,100,83,86,102,89,205,97,206,85,82,67,5,30,36,52,38,76,3,41,8,178,90,77,139,138,84,147])
    chosen = [LIB[i] for i in dict.fromkeys(order)]
    for p in sorted(Path(".").glob(key + "_*.paths")):
        for line in rows(p)[80:]:
            t = list(map(int, line))
            if t not in chosen:
                chosen.append(t)
    return "".join(" ".join(map(str, v)) + "\n" for v in chosen)

def main():
    t0 = time.monotonic()
    for letter, expected in DIGESTS.items():
        got = sha256_file(Path(f"Multiplier_trees_{letter}.zip"))
        assert got == expected, f"SHA mismatch for {letter}: {got} != {expected}"
    print(f"Verified SHA-256 of Multiplier_trees_A.zip and B.zip", flush=True)

    # Compile independent checker with UBSan & -ffp-contract=off
    bin_path = Path("check_bin").resolve()
    cmd = [
        "/usr/bin/clang++", "-std=c++20", "-O3", "-ffp-contract=off",
        "-fsanitize=undefined", "-fno-sanitize-recover=all",
        "-Wl,-stack_size,0x4000000", "-Wno-unqualified-std-cast-call",
        "check.cpp", "-o", str(bin_path),
    ]
    subprocess.run(cmd, check=True)
    print(f"Compiled {bin_path}", flush=True)

    grid = {}
    for s in Path("grid").read_text().splitlines():
        k, a, b, l, r, x, y, q, h = s.split()
        grid[k] = [a, b, l, r, x, y, h]
    assert len(grid) == 111

    tasks = []
    for letter in ("A", "B"):
        with ZipFile(f"Multiplier_trees_{letter}.zip") as zf:
            for name in zf.namelist():
                if name.startswith("cert/") and name.endswith(".zst"):
                    key = name[5:-4]
                    tasks.append((letter, key, name))
    assert len(tasks) == 111, len(tasks)
    print(f"Running {len(tasks)} roots at threshold {THRESHOLD}/1000000 with {WORKERS} workers (SECONDS13={SECONDS13})", flush=True)

    out_dir = Path("out")
    out_dir.mkdir(exist_ok=True)
    points_src = Path("points").resolve()

    def run_one(item):
        letter, key, zname = item
        s0 = time.monotonic()
        with ZipFile(f"Multiplier_trees_{letter}.zip") as zf:
            raw = zstd.decompress(zf.read(zname))
        with tempfile.TemporaryDirectory(prefix=f"13a_{key}_") as td:
            tdp = Path(td)
            os.symlink(points_src, tdp / "points")
            (tdp / "challenges").write_text(make_challenges(key))
            env = os.environ.copy()
            env["SECONDS13"] = str(SECONDS13)
            args = [str(bin_path), *grid[key], str(THRESHOLD)]
            p = subprocess.run(args, input=raw, cwd=tdp, env=env, capture_output=True, timeout=SECONDS13 + 120)
            elapsed = round(time.monotonic() - s0, 2)
            out_text = p.stdout.decode("utf-8", "replace")
            err_text = p.stderr.decode("utf-8", "replace")
            (out_dir / f"{key}.log").write_text(out_text + ("\nSTDERR:\n" + err_text if err_text else ""))
            accepted = (p.returncode == 0 and f"INDEPENDENT ADAPTIVE ACCEPTED {THRESHOLD}/1000000" in out_text and "PASS " in out_text and not err_text.strip())
            last_pass = [ln for ln in out_text.splitlines() if ln.startswith("PASS ") or ln.startswith("END ") or ln.startswith("INDEPENDENT ")]
            return {
                "key": key, "letter": letter, "ok": accepted, "rc": p.returncode,
                "elapsed": elapsed, "sha256_raw": hashlib.sha256(raw).hexdigest(),
                "tail": last_pass[-3:], "stderr": err_text[:300]
            }

    results = []
    passed = 0
    failed = 0
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = [ex.submit(run_one, item) for item in tasks]
        for fut in as_completed(futs):
            res = fut.result()
            results.append(res)
            if res["ok"]:
                passed += 1
            else:
                failed += 1
            print(f"[{passed+failed:3d}/111] {res['key']:6s} {'PASS' if res['ok'] else 'FAIL'} {res['elapsed']:6.2f}s rc={res['rc']} {res['tail'][-1] if res['tail'] else res['stderr']}", flush=True)

    summary = {
        "threshold": THRESHOLD,
        "total": len(results),
        "passed": passed,
        "failed": failed,
        "elapsed_total": round(time.monotonic() - t0, 2),
        "failed_keys": [r["key"] for r in results if not r["ok"]],
        "results": sorted(results, key=lambda r: r["key"]),
    }
    Path(f"summary_{THRESHOLD}.json").write_text(json.dumps(summary, indent=2))
    print(f"=== COMPLETE: {passed}/{len(results)} PASSED, {failed} FAILED in {summary['elapsed_total']}s ===", flush=True)
    if failed:
        sys.exit(1)

if __name__ == "__main__":
    main()
