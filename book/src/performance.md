# Muda Performance & Scale Benchmarks

<p align="center">
  <img src="media/benchmark-chart.svg" alt="muda benchmark profile" width="920">
</p>

Measured by `.github/workflows/bench.yml` on GitHub-hosted `ubuntu-latest` runners (`rustc 1.100.1`), median of 5 runs over synthetic Git histories built by `scripts/bench.py`. The script writes its own rates file for `muda statement --rates`.

## Latest `main` Hosted Run (`678.1 KiB` Stripped Binary, `Intel Xeon 6975P-C`)

| Commits Reachable from `HEAD` | `statement` Latency (`--rates`) | Effective Rate |
| ---: | ---: | ---: |
| `50` | `9.38 ms` | `5,330 commits/s` |
| `250` | `13.44 ms` | `18,601 commits/s` |
| `500` | `17.52 ms` | `28,539 commits/s` |

## Indexed vs Pre-Index Attribution Comparison (`AMD EPYC 9V74` / `9V45`)

The indexed and pre-index results came from separate hosted runs (AMD EPYC 9V74 for the indexed binary, AMD EPYC 9V45 for the pre-index binary), so small deltas mix code and runner variance; the scale of the difference does not.

| Commits Reachable from `HEAD` | Indexed Binary (`678.1 KiB`) | Effective Rate | Pre-Index Binary (`670.0 KiB`) | Effective Rate |
| ---: | ---: | ---: | ---: | ---: |
| `50` | `14.31 ms` | `3,494 commits/s` | `38.22 ms` | `1,308 commits/s` |
| `250` | `18.67 ms` | `13,390 commits/s` | `39.91 ms` | `6,264 commits/s` |
| `500` | `26.23 ms` | `19,062 commits/s` | `44.05 ms` | `11,351 commits/s` |
