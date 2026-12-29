import json, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

TARGET = int(sys.argv[1]) if len(sys.argv) > 1 else 2055
WORKERS = int(sys.argv[2]) if len(sys.argv) > 2 else 4
MAX_LEAVES = int(sys.argv[3]) if len(sys.argv) > 3 else 4000000

bin_path = Path("test_bin").resolve()
out_dir = Path(f"out_{TARGET}")
out_dir.mkdir(exist_ok=True)

def run_idx(i):
    t0 = time.monotonic()
    p = subprocess.run([str(bin_path), str(TARGET), "tree", "128", str(i), str(i+1), str(MAX_LEAVES), "100"],
                       capture_output=True, text=True, timeout=3600)
    dt = round(time.monotonic() - t0, 2)
    nl = chr(10)
    (out_dir / f"idx_{i:03d}.log").write_text(p.stdout + (nl + "STDERR:" + nl + p.stderr if p.stderr else ""))
    ok = (p.returncode == 0 and f"passed 1 / 1" in p.stdout and "CLEAR" in p.stdout and "fails 0" in p.stdout)
    lines = [l.strip() for l in p.stdout.splitlines() if l.strip()]
    last = lines[-2] if len(lines) >= 2 else (lines[-1] if lines else "")
    return {"idx": i, "ok": ok, "rc": p.returncode, "dt": dt, "last": last}

t0 = time.monotonic()
res = []
done = 0
passed = 0
with ThreadPoolExecutor(max_workers=WORKERS) as ex:
    futs = [ex.submit(run_idx, i) for i in range(128)]
    for f in as_completed(futs):
        r = f.result()
        res.append(r)
        done += 1
        if r["ok"]:
            passed += 1
        if done % 16 == 0 or not r["ok"] or r["dt"] > 5.0:
            print(f"[T={TARGET}] [{done:3d}/128] idx={r['idx']:3d} {'PASS' if r['ok'] else 'FAIL'} {r['dt']:6.2f}s | {r['last']}", flush=True)

summary = {"target": TARGET, "done": done, "passed": passed, "failed": done - passed, "elapsed": round(time.monotonic()-t0, 2), "failed_idx": [r["idx"] for r in res if not r["ok"]], "results": sorted(res, key=lambda x: x["idx"])}
Path(f"summary_{TARGET}.json").write_text(json.dumps(summary, indent=2))
print(f"=== 22f TARGET {TARGET} DONE: {passed}/128 PASSED in {summary['elapsed']}s (failed: {summary['failed_idx']}) ===", flush=True)
sys.exit(0 if passed == 128 else 1)
