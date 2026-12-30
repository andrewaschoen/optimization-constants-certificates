import hashlib, os, re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from zipfile import ZipFile
from compression import zstd

THRESHOLD = int(sys.argv[1])
WORKERS = int(sys.argv[2])
SECONDS13 = int(sys.argv[3])
LIMIT = sys.argv[4] if len(sys.argv) > 4 else "30000"
EFFORT = sys.argv[5] if len(sys.argv) > 5 else "8"
SPAN = sys.argv[6] if len(sys.argv) > 6 else "128"

KEYS = ["W1"]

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

def make_full_challenges(key):
    chosen = list(LIB)
    seen = {tuple(v) for v in chosen}
    for p in sorted(Path(".").glob("*.paths")):
        for row in rows(p):
            t = list(map(int, row))
            if tuple(t) not in seen:
                seen.add(tuple(t))
                chosen.append(t)
    return "".join(" ".join(map(str, v)) + "\n" for v in chosen)

grid = {}
for s in Path("grid").read_text().splitlines():
    k, a, b, l, r, x, y, q, h = s.split()
    grid[k] = [a, b, l, r, x, y, h]

bin_path = Path(__file__).resolve().parent / "check_bin"  # built by build.sh in this directory
points_src = Path("points").resolve()
out_dir = Path(f"out_r2_{THRESHOLD}")
out_dir.mkdir(exist_ok=True)

def find_raw(key):
    # The certificate repository stores the trees unpacked as verifier/cert/<key>.zst.
    unpacked = Path("cert") / f"{key}.zst"
    if unpacked.exists():
        return "cert", zstd.decompress(unpacked.read_bytes())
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
    with tempfile.TemporaryDirectory(prefix=f"13a_r2_{THRESHOLD}_{key}_") as td:
        tdp = Path(td)
        os.symlink(points_src, tdp / "points")
        (tdp / "challenges").write_text(ch)
        env = os.environ.copy()
        env["SECONDS13"] = str(SECONDS13)
        env["LIMIT"] = str(LIMIT)
        env["EFFORT"] = str(EFFORT)
        env["SPAN"] = str(SPAN)
        p = subprocess.run([str(bin_path), *grid[key], str(THRESHOLD)],
                           input=raw, cwd=tdp, env=env, capture_output=True, timeout=SECONDS13 + 300)
        dt = round(time.monotonic() - t0, 2)
        out_text = p.stdout.decode("utf-8", "replace")
        err_text = p.stderr.decode("utf-8", "replace")
        (out_dir / f"{key}.log").write_text(out_text + ("\nSTDERR:\n" + err_text if err_text else ""))
        ok = (p.returncode == 0 and f"INDEPENDENT ADAPTIVE ACCEPTED {THRESHOLD}/1000000" in out_text and "PASS " in out_text and not err_text.strip())
        tail = [ln for ln in out_text.splitlines() if ln.startswith("PASS ") or ln.startswith("END ") or ln.startswith("INDEPENDENT ")]
        last = tail[-1] if tail else (err_text.strip().splitlines()[-1] if err_text.strip() else "")
        return key, ok, p.returncode, dt, last

t0 = time.monotonic()
passed = 0
failed = []
with ThreadPoolExecutor(max_workers=WORKERS) as ex:
    futs = []
    for i, k in enumerate(KEYS):
        if i > 0: time.sleep(2)
        futs.append(ex.submit(run_one, k))
    for fut in as_completed(futs):
        key, ok, rc, dt, last = fut.result()
        if ok: passed += 1
        else: failed.append(key)
        print(f"[T={THRESHOLD}] {key:5s} {'PASS' if ok else 'FAIL'} {dt:7.2f}s rc={rc} {last}", flush=True)

print(f"=== 13A T={THRESHOLD} DONE: {passed}/{len(KEYS)} PASSED in {time.monotonic()-t0:.1f}s (failed={failed}) ===", flush=True)
