# Muda Documentation

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="media/lockup-dark.svg">
    <img src="media/lockup-light.svg" alt="muda" width="760">
  </picture>
</p>

Welcome to the documentation suite for `muda` (Japanese for *waste*), the zero-dependency Git rework meter and monthly statement generator in the Retrospective Line.

## Documentation Index

| Document | Audience | Contents |
| :--- | :--- | :--- |
| [Operator & Integrator Guide](GUIDE.md) | Engineering leads & CI authors | Installation, `statement` flags, UTC month windowing, `rates.json`, GitHub Actions `fetch-depth: 0` recipe |
| [Briefing](BRIEFING.md) | Engineering leads & reviewers | The problem, why it matters, the mechanism, and a measured run with the commands that reproduce it |
| [Technical Architecture](ARCHITECTURE.md) | Systems engineers & contributors | Reachable Git DAG walker, three rework classifiers & cause joins, exact integer minor-unit pricer, repo write guard |
| [Wire Formats & Schemas](FORMATS.md) | FinOps & dashboard integrators | `rates.json` (`schema/rates.schema.json`) and monthly statement JSON (`schema/statement.schema.json`) |
| [Ecosystem Comparison](COMPARISON.md) | Engineering leaders | How `muda` differs from DORA/git-churn dashboards (LinearB/Swarmia), token billing, and `catchledger` |
| [Performance & Scale](PERFORMANCE.md) | Infrastructure teams | Hosted `ubuntu-latest` statement latency (`50` to `500` commits in `9.38` to `17.52 ms`) |
| [Frequently Asked Questions](FAQ.md) | All users | Crates.io/PyPI naming warning (`muda` collision), `unjoined` items, UTC month boundaries, shallow clones |

## Machine-Readable Contracts

- Schemas: [`../schema/rates.schema.json`](../schema/rates.schema.json), [`../schema/statement.schema.json`](../schema/statement.schema.json)
- Example Rate Card: [`../examples/rates.json`](../examples/rates.json)

## Distribution, Containers, Manual Page, and Reproducible Benchmarks

- **Unix Installer**: [`../install.sh`](../install.sh) (`curl -fsSL https://raw.githubusercontent.com/david-engelmann/muda/main/install.sh | sh`)
- **Windows PowerShell Installer**: [`../install.ps1`](../install.ps1) (`irm https://raw.githubusercontent.com/david-engelmann/muda/main/install.ps1 | iex`)
- **Manual Page**: [`../man/muda.1`](../man/muda.1) (`man ./man/muda.1`)
- **Container Image**: [`../Dockerfile`](../Dockerfile) (`docker build -t muda:local .`)
- **Reproducible Scale Benchmark**: [`../scripts/bench.py`](../scripts/bench.py) (`python3 scripts/bench.py`)
