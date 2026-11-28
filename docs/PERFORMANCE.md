# Muda Performance & Scale Benchmarks

<p align="center">
  <img src="media/benchmark-chart.svg" alt="muda benchmark profile" width="920">
</p>

Measured by the hosted benchmark workflow (`.github/workflows/bench.yml`) on GitHub-hosted `ubuntu-latest` runners (`rustc 1.100.1`), median of 5 runs over synthetic Git histories built by `scripts/bench.py`, with `--rates examples/rates.json`. Two code states are shown: the indexed code (the `HistoryIndex` attribution index with native Windows and macOS support) and the pre-index code it replaced. Each state was measured on its own hosted run (AMD EPYC 9V74 for the indexed binary, AMD EPYC 9V45 for the pre-index binary), so small deltas mix code and runner variance; the scale of the difference does not.

## Monthly Statement Latency Across Git History Sizes

| Commits Reachable from `HEAD` | Indexed Binary (`678.1 KiB`) | Effective Rate | Pre-Index Binary (`670.0 KiB`) | Effective Rate |
| ---: | ---: | ---: | ---: | ---: |
| `50` | `14.31 ms` | `3,494 commits/s` | `38.22 ms` | `1,308 commits/s` |
| `250` | `18.67 ms` | `13,390 commits/s` | `39.91 ms` | `6,264 commits/s` |
| `500` | `26.23 ms` | `19,062 commits/s` | `44.05 ms` | `11,351 commits/s` |
