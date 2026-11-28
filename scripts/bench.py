#!/usr/bin/env python3
"""Reproducible scale benchmark harness for muda (uses git fast-import for fast setup).

Usage:
    python3 scripts/bench.py [--bin PATH] [--commits 250] [--json]
"""
import argparse
import json
import pathlib
import subprocess
import tempfile
import time


def measure(cmd: list[str], runs: int = 5) -> float:
    samples = []
    for _ in range(runs):
        t0 = time.perf_counter()
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        samples.append((time.perf_counter() - t0) * 1000.0)
    samples.sort()
    return round(samples[len(samples) // 2], 2)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bin", default="target/release/muda")
    ap.add_argument("--commits", type=int, default=250)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    bin_path = pathlib.Path(args.bin)
    if not bin_path.exists():
        subprocess.run(["cargo", "build", "--release", "--locked"], check=True)

    with tempfile.TemporaryDirectory() as tmp:
        rdir = pathlib.Path(tmp) / "repo"
        rdir.mkdir()
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=rdir, check=True)

        # Build initial history via git fast-import in one subprocess call
        stream = []
        base_ts = 1772366400  # 2026-03-01T12:00:00Z
        for idx in range(args.commits):
            mark = idx + 1
            blob_data = f"rev {idx}\n".encode("utf-8")
            msg = f"Task {idx % 40}\n".encode("utf-8")
            ts = base_ts + idx * 3600
            stream.append(f"blob\nmark :{mark}\ndata {len(blob_data)}\n".encode("utf-8") + blob_data)
            commit_hdr = (
                f"commit refs/heads/main\nmark :{args.commits + mark}\n"
                f"author Bench <bench@example.com> {ts} +0000\n"
                f"committer Bench <bench@example.com> {ts} +0000\n"
                f"data {len(msg)}\n"
            ).encode("utf-8") + msg
            if idx > 0:
                commit_hdr += f"from :{args.commits + idx}\n".encode("utf-8")
            commit_hdr += f"M 100644 :{mark} file_{idx % 15}.txt\n".encode("utf-8")
            stream.append(commit_hdr)
        subprocess.run(["git", "fast-import", "--quiet"], cwd=rdir, input=b"".join(stream), check=True)

        rates = pathlib.Path(tmp) / "rates.json"
        rates.write_text(json.dumps({
            "currency": "USD",
            "per_item": {"revert": "45.00", "fix-forward": "25.00", "redone": "35.00"},
        }), encoding="utf-8")
        out = pathlib.Path(tmp) / "statement.json"
        ms = measure([str(bin_path), "statement", str(rdir), "--month", "2026-03", "--rates", str(rates), "-o", str(out)])
        results = {
            "commits": args.commits,
            "statement_ms": ms,
            "commits_per_sec": round(args.commits / (max(ms, 0.001) / 1000.0)),
        }

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for k, v in results.items():
            print(f"{k}: {v}")


if __name__ == "__main__":
    main()
