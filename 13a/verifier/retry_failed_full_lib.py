import hashlib, json, os, re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from zipfile import ZipFile
from compression import zstd

THRESHOLD = int(sys.argv[1]) if len(sys.argv) > 1 else 244550
WORKERS = int(sys.argv[2]) if len(sys.argv) > 2 else 6
SECONDS13 = int(sys.argv[3]) if len(sys.argv) > 3 else 3600

KEYS = ["12_9", "12_15", "w4_-3", "10_3", "M8_15", "M10_9", "M10_15", "M8_9", "10_-3", "j1a", "8_3", "W1", "n2_-3", "D-2", "B-1"]

def rows(p: Path):
    return [l.split() for l in p.read_text().splitlines() if l.strip()]

def load_lib():
    w = []
    for s in Path("xp.h").read_text().splitlines():
        if not s.startswith("{{"): continue
        v = list(map(int, re.findall(r"-?\d+", s.split("//")[0])))
        w.append([len(v) // 2] + v)
    w.extend([list(map(int, row)) for row in rows(Path("p5"))])
    return w

LIB = load_lib()
JOBS = rows(Path("jobs"))

def make_full_challenges(key: str) -> str:
    order = []
    for r in JOBS:
        k, i, pr, q, a, b, jj = r
        if k == key and jj != "-":
            order.extend(map(int, jj.split(",")))
    order.extend([141,100,83,86,102,89,205,97,206,85,82,67,5,30,36,52,38,76,3,41,8,178,90,77,139,138,84,147])
    order.extend(range(len(LIB)))
    chosen = [LIB[i] for i in dict.fromkeys(order)]
    for p in sorted(Path(".").glob(key + "_*.paths")):
        for line in rows(p)[80:]:
            t = list(map(int, line))
            if t not in chosen:
                chosen.append(t)
    # Also include extra discovered paths from all *.paths files!
    for p in sorted(Path(".").glob("*.paths")):
        for line in rows(p)[80:]:
            t = list(map(int, line))
            if t not in chosen:
                chosen.append(t)
    return "".join(" ".join(map(str, v)) + "\n" for v in chosen)

grid = {}
for s in Path("grid").read_text().splitlines():
    k, a, b, l, r, x, y, q, h = s.split()
    grid[k] = [a, b, l, r, x, y, h]

bin_path = Path("check_bin").resolve()
points_src = Path("points").resolve()
out_dir = Path("out_retry_full")
out_dir.mkdir(exist_ok=True)

def find_raw(key):
    for letter in ("A", "B"):
        with ZipFile(f"Multiplier_trees_{letter}.zip") as zf:
            zname = f"cert/{key}.zst"
            if zname in zf.namelist():
                return letter, zstd.decompress(zf.read(zname))
    raise KeyError(key)

def run_one(key):
    t0 = time.monotonic()
    letter, raw = find_raw(key)
    ch = make_full_challenges(key)
    with tempfile.TemporaryDirectory(prefix=f"13a_r_{key}_") as td:
        tdp = Path(td)
        os.symlink(points_src, tdp / "points")
        (tdp / "challenges").write_text(ch)
        env = os.environ.copy()
        env["SECONDS13"] = str(SECONDS13)
        p = subprocess.run([str(bin_path), *grid[key], str(THRESHOLD)],
                           input=raw, cwd=tdp, env=env, capture_output=True, timeout=SECONDS13 + 120)
        dt = round(time.monotonic() - t0, 2)
        out_text = p.stdout.decode("utf-8", "replace")
        err_text = p.stderr.decode("utf-8", "replace")
        (out_dir / f"{key}.log").write_text(out_text + ("\nSTDERR:\n" + err_text if err_text else ""))
        ok = (p.returncode == 0 and f"INDEPENDENT ADAPTIVE ACCEPTED {THRESHOLD}/1000000" in out_text and "PASS " in out_text and not err_text.strip())
        tail = [ln for ln in out_text.splitlines() if ln.startswith("PASS ") or ln.startswith("END ") or ln.startswith("INDEPENDENT ")]
        return {"key": key, "letter": letter, "ok": ok, "rc": p.returncode, "elapsed": dt,
                "sha256_raw": hashlib.sha256(raw).hexdigest(), "tail": tail[-3:], "stderr": err_text[:200]}

t0 = time.monotonic()
results = []
passed = 0
with ThreadPoolExecutor(max_workers=WORKERS) as ex:
    futs = [ex.submit(run_one, k) for k in KEYS]
    for fut in as_completed(futs):
        r = fut.result()
        results.append(r)
        if r["ok"]: passed += 1
        print(f"[retry {len(results):2d}/{len(KEYS)}] {r['key']:6s} {'PASS' if r['ok'] else 'FAIL'} {r['elapsed']:7.2f}s rc={r['rc']} {r['tail'][-1] if r['tail'] else r['stderr']}", flush=True)

summary = {"threshold": THRESHOLD, "passed": passed, "total": len(KEYS), "elapsed": round(time.monotonic()-t0, 2),
           "failed_keys": [r["key"] for r in results if not r["ok"]], "results": results}
Path(f"summary_retry_{THRESHOLD}.json").write_text(json.dumps(summary, indent=2))
print(f"=== RETRY COMPLETE: {passed}/{len(KEYS)} PASSED in {summary['elapsed']}s (failed: {summary['failed_keys']}) ===", flush=True)
