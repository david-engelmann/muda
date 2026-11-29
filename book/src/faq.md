# Muda Frequently Asked Questions

### Why shouldn't I run `cargo install muda` or `pip install muda` from public registries?
Both `crates.io/crates/muda` (`0.22.0`, a Tauri GUI menu bar library) and `pypi.org/project/muda` (`0.4.1`, a musical data augmentation library) are unrelated third-party packages. This project's own package name is settled: it is `muda-ai` on both `crates.io` and `PyPI` (under `SB-43`), and the `muda` binary and library target names are unchanged. Install `muda` via `install.sh` / GitHub Releases from `david-engelmann/muda` or from source via `cargo install --git https://github.com/david-engelmann/muda --locked`.

### Why did my CI job miss causes from last month?
GitHub Actions `actions/checkout@v4` defaults to `fetch-depth: 1` (a single shallow commit). Always configure `fetch-depth: 0` when running `muda statement` in CI so `revert` and `fix-forward` trailers can join against earlier commits across month boundaries.

### How are commits near midnight on the 1st of the month bucketed?
`muda` buckets commits strictly by **author timestamp in UTC** inside `[YYYY-MM-01T00:00:00Z, next-month-01T00:00:00Z)`. A commit authored at `2026-01-31T20:30:00-05:00` equals `2026-02-01T01:30:00Z` and is billed on the `2026-02` statement.
