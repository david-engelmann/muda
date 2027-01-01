<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/media/lockup-dark.svg">
    <img src="docs/media/lockup-light.svg" alt="muda" width="780">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/david-engelmann/muda/actions/workflows/ci.yml"><img src="https://github.com/david-engelmann/muda/actions/workflows/ci.yml/badge.svg" alt="ci"></a>
  <a href="https://github.com/david-engelmann/muda/actions/workflows/clean-install.yml"><img src="https://github.com/david-engelmann/muda/actions/workflows/clean-install.yml/badge.svg" alt="clean-install"></a>
  <a href="https://github.com/david-engelmann/muda/actions/workflows/docs.yml"><img src="https://github.com/david-engelmann/muda/actions/workflows/docs.yml/badge.svg" alt="docs"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-orange.svg" alt="MIT License"></a>
</p>

# muda

Meters the rework tax across a fleet. Every reverted diff, redone task, and fix-forward is charged to the instruction that caused it, and the charges come back as an itemized statement.

Muda is a command line tool that reads one git repository's whole history and writes an itemized statement for one stated calendar month as JSON. The read covers the commits reachable from the checked out HEAD, so work that lives only on unmerged branches is not read. Check out the branch whose history the statement should cover. It finds the month's rework, commits that revert an earlier commit, commits that fix one forward, and tasks done twice, and it bills every item to the commit that caused it, with the join stated on the item itself. An item whose cause cannot be named from the record is listed as unjoined with the reason, never silently billed and never dropped. Catchledger prices checks, muda prices work.

```console
$ muda statement --month 2026-01 demo
{
  "month": "2026-01",
  "window": {
    "from": "2026-01-01",
    "to": "2026-02-01"
  },
  "commits_read": 2,
  "merges_read": 0,
  "causes": [
    {
      "cause": "7b5cc76ab7533dcbecb076996b9ebbbceddd4f19",
      "items": [
        {
          "sha": "b2d53b23e15ec4ea0b6545f4794ef38d55024b83",
          "class": "revert",
          "join": "revert subject"
        }
      ]
    }
  ],
  "unjoined": [],
  "totals": {
    "items": 1,
    "per_class": {
      "revert": 1,
      "fix-forward": 0,
      "redone": 0
    },
    "per_cause": {
      "7b5cc76ab7533dcbecb076996b9ebbbceddd4f19": 1
    },
    "unjoined": 0
  }
}
```

## Run it

Muda walks the history git reports for one repository, classifies the rework whose author timestamp falls in the stated month, and bills each item to the commit that caused it.

Clone the repository, build it, and take the March statement of a two-commit history where the second commit fixes the first forward. The committed example rates card prices it.

```sh
git clone https://github.com/david-engelmann/muda.git
cd muda
cargo build --quiet
git init -q ../ledger
cd ../ledger
export GIT_AUTHOR_NAME="J. Doe" GIT_AUTHOR_EMAIL="jdoe@example.com" GIT_COMMITTER_NAME="J. Doe" GIT_COMMITTER_EMAIL="jdoe@example.com"
git config commit.gpgsign false
echo "total = a + b" > report.py
git add .
GIT_AUTHOR_DATE="2026-03-02T09:00:00+00:00" GIT_COMMITTER_DATE="2026-03-02T09:00:00+00:00" git commit -q -m "Add the report total"
echo "total = a + b + c" > report.py
GIT_AUTHOR_DATE="2026-03-04T09:00:00+00:00" GIT_COMMITTER_DATE="2026-03-04T09:00:00+00:00" git commit -q -am "Count the third column" -m "Fixes: $(git rev-parse HEAD)"
cd ../muda
./target/debug/muda statement --month 2026-03 --rates examples/rates.json ../ledger
```

```text
{
  "month": "2026-03",
  "window": {
    "from": "2026-03-01",
    "to": "2026-04-01"
  },
  "commits_read": 2,
  "merges_read": 0,
  "causes": [
    {
      "cause": "fd62f125165f818f4a2575aad89b06ac5a9e03f3",
      "items": [
        {
          "sha": "87a99754ff2ddb968cc4ec07c93cdda6ad0ae472",
          "class": "fix-forward",
          "join": "fixes trailer"
        }
      ]
    }
  ],
  "unjoined": [],
  "totals": {
    "items": 1,
    "per_class": {
      "revert": 0,
      "fix-forward": 1,
      "redone": 0
    },
    "per_cause": {
      "fd62f125165f818f4a2575aad89b06ac5a9e03f3": 1
    },
    "unjoined": 0
  },
  "priced": {
    "currency": "USD",
    "items_priced": 1,
    "per_class": {
      "revert": {
        "items": 0,
        "rate": "15.00",
        "amount": "0.00"
      },
      "fix-forward": {
        "items": 1,
        "rate": "7.50",
        "amount": "7.50"
      },
      "redone": {
        "items": 0,
        "rate": "4.00",
        "amount": "0.00"
      }
    },
    "per_cause": [
      {
        "cause": "fd62f125165f818f4a2575aad89b06ac5a9e03f3",
        "amount": "7.50"
      }
    ],
    "total": "7.50"
  }
}
```

The fix-forward joins by its `Fixes:` trailer, so it is billed to the commit the trailer names, and the example card prices it at 7.50. The dates, the author and the committer are pinned and signing is off for the example, so the shas come out the same on every run.

A larger history that carries all three classes and one unjoined item is built by [examples/rework-statement.sh](examples/rework-statement.sh), and its full statement is committed as [examples/rework-statement.out](examples/rework-statement.out). The fix-forward whose trailer names a commit that is not in the read is listed as unjoined and left out of the priced total, which is 26.50 for the other three items.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/media/muda-rework-statement-dark.svg">
    <img src="docs/media/muda-rework-statement-light.svg" alt="muda statement classes, the unjoined reason, and the priced total for the rework-statement example" width="880">
  </picture>
</p>

<p align="center">
  <img src="docs/media/money-shot.gif" alt="muda statement and write-isolation CLI capture" width="880">
</p>

## Scope and boundaries

| muda does | muda does not |
|---|---|
| Read the commits reachable from the checked out HEAD of one git repository | Read unmerged branches, other repositories, or session traces |
| Classify reverts, fix-forwards, and tasks done twice whose author timestamp falls in the stated month, read in UTC | Report rework from any other month in the same statement |
| Bill each item to the commit that caused it and name the join on the item | Join a cause onward to the instruction, prompt, or agent behind the commit, which is not built yet |
| List an item whose cause cannot be named as unjoined, with the reason | Bill a guessed cause or drop the item |
| Price the joined items from a rates card, exact in minor units | Price unjoined items or convert between currencies |
| Write the statement as JSON to stdout, or to a file with -o | Write anything inside the repository it reads |

## Related repos

These tools work on the same kind of record from other angles. Each one is a separate repository and runs on its own.

- [catchledger](https://github.com/david-engelmann/catchledger) records fires, blocks, true catches, false blocks, flake rate, runtime, and cost per catch for each gate, joined from CI logs to what happened next.
- [flighttape](https://github.com/david-engelmann/flighttape) lands every agent run as one bundle of events, tool calls, diffs, spend, timings, and the outcome.
- [onrecord](https://github.com/david-engelmann/onrecord) keeps cross-session claims with their evidence receipts and supersession chains.
- [tetlock](https://github.com/david-engelmann/tetlock) records plain-sentence pre-action expectations and grades them against what happened.
- [unheard](https://github.com/david-engelmann/unheard) scores every instruction by observed obedience across runs and names the ones agents systematically ignore.
- [bluepencil](https://github.com/david-engelmann/bluepencil) strikes ignored rules, rewrites misread ones, and promotes buried ones with quoted receipts.
- [retroforge](https://github.com/david-engelmann/retroforge) turns multi-session flight tapes into a proposal against an agent setup, each hunk annotated with the trace moments behind it.
- [secondtake](https://github.com/david-engelmann/secondtake) compares traces from before and after a setup change on cost, time, rework, and rescue rate, and ends in a keep, tune, or revert proposal.
- [touchstone](https://github.com/david-engelmann/touchstone) tracks proposed setup changes as registered experiments with keep, kill, or rerun verdicts.
- [impatient-programming](https://github.com/david-engelmann/impatient-programming) states the ten engineering principles and executable document guard governing the line.

<p align="center">
  <img src="docs/media/retrospective-arc.svg" alt="Retrospective Line ten-repository architecture" width="900">
</p>

## Architecture

<p align="center">
  <img src="docs/media/architecture.svg" alt="muda scrubbed Git DAG and minor-unit billing architecture" width="900">
</p>

## Performance

<p align="center">
  <img src="docs/media/benchmark-chart.svg" alt="muda benchmark profile" width="900">
</p>

Measured on a GitHub-hosted `ubuntu-latest` runner (`Intel Xeon 6975P-C`, `--release`, `678.1 KiB` zero-dependency stripped binary). Details in [docs/PERFORMANCE.md](docs/PERFORMANCE.md):

| Commits Reachable from `HEAD` | `statement` Latency (`--rates`) | Throughput |
| ---: | ---: | ---: |
| `50` | `9.38 ms` | `5,330 commits/s` |
| `250` | `13.44 ms` | `18,601 commits/s` |
| `500` | `17.52 ms` | `28,539 commits/s` |

## Docs

- [docs/README.md](docs/README.md) & [Searchable Handbook](https://david-engelmann.github.io/muda/) index the operator guide, the architecture, the wire formats, the comparison, the performance notes, and the FAQ.
- [docs/GUIDE.md](docs/GUIDE.md) covers the statement flags, the UTC month window, the rates card, and running muda in CI.
- [book/src/SUMMARY.md](book/src/SUMMARY.md) is the table of contents for the handbook built from the same pages.
- [schema/](schema/) holds the JSON schemas for the rates card and the statement.
- [docs/BRIEFING.md](docs/BRIEFING.md) is the problem, the mechanism, and a measured run with the commands to repeat it.
- [examples/](examples/README.md) lists the committed rates card and the runnable rework statement example.
- [man/muda.1](man/muda.1) is the manual page.
- [CONTRACT.md](CONTRACT.md) is the specification every behaviour is held to.
- [CHANGELOG.md](CHANGELOG.md) records each release.

## Install

A Rust toolchain (1.78 or newer) and Git on `PATH` are the prerequisites. `muda` compiles and runs natively on Linux, macOS, and Windows with zero external crate dependencies (`/dev/urandom` on Unix and `BCryptGenRandom` on Windows back atomic `-o` sibling writes). Clone the repository and install the binary from source:

```console
$ git clone https://github.com/david-engelmann/muda
$ cd muda
$ cargo install --path . --locked
```

The installed binary is named `muda` and lands in Cargo's bin directory (`$HOME/.cargo/bin` by default), and the quickstart below assumes that directory is on `PATH`. In `Cargo.toml`, the package is named `muda-ai` (`[package] name = "muda-ai"`, with library and binary targets both named `muda`), because bare `cargo install muda` (`0.22.0`) and `pip install muda` (`0.4.1`) name unrelated packages on `crates.io` and `PyPI`. No GitHub Release or `crates.io` build has been published yet, so installing from this repository is the route today. The Git read is a scrubbed subprocess call to `git` on `PATH`.

## Quickstart

Build a small repository with one reverted commit in its January history, then take its January statement. The dates are pinned so the history is the same history every time it is built.

```console
$ git init -q demo
$ cd demo
$ git config commit.gpgsign false
$ git config user.name "J. Doe"
$ git config user.email "jdoe@example.com"
$ echo "button" > export.py
$ git add .
$ GIT_AUTHOR_NAME="J. Doe" GIT_AUTHOR_EMAIL="jdoe@example.com" GIT_COMMITTER_NAME="J. Doe" GIT_COMMITTER_EMAIL="jdoe@example.com" GIT_AUTHOR_DATE="2026-01-05T09:00:00+00:00" GIT_COMMITTER_DATE="2026-01-05T09:00:00+00:00" git commit -q -m "Add the export button"
$ echo "no button" > export.py
$ GIT_AUTHOR_NAME="J. Doe" GIT_AUTHOR_EMAIL="jdoe@example.com" GIT_COMMITTER_NAME="J. Doe" GIT_COMMITTER_EMAIL="jdoe@example.com" GIT_AUTHOR_DATE="2026-01-12T09:00:00+00:00" GIT_COMMITTER_DATE="2026-01-12T09:00:00+00:00" git commit -q -am 'Revert "Add the export button"'
$ cd ..
$ muda statement --month 2026-01 demo
{
  "month": "2026-01",
  "window": {
    "from": "2026-01-01",
    "to": "2026-02-01"
  },
  "commits_read": 2,
  "merges_read": 0,
  "causes": [
    {
      "cause": "7b5cc76ab7533dcbecb076996b9ebbbceddd4f19",
      "items": [
        {
          "sha": "b2d53b23e15ec4ea0b6545f4794ef38d55024b83",
          "class": "revert",
          "join": "revert subject"
        }
      ]
    }
  ],
  "unjoined": [],
  "totals": {
    "items": 1,
    "per_class": {
      "revert": 1,
      "fix-forward": 0,
      "redone": 0
    },
    "per_cause": {
      "7b5cc76ab7533dcbecb076996b9ebbbceddd4f19": 1
    },
    "unjoined": 0
  }
}
```

The statement reads the whole history and bills the one item in the window. The revert is charged to the commit it reverts, and the join is named on the item, revert subject here because the revert's subject quotes the original subject. The totals count items per class and per cause, in counts only.

## Usage

Traces end at the session while outcomes live in git, so no run can be priced by whether its work survived, and a fast run that generates tomorrow's revert looks identical to a fast run that shipped. Muda makes that join on the git side. Its one subcommand is statement. The month is named with --month and is required, in the form 2026-01. A commit is counted in the month its author timestamp falls in, read in UTC, so a commit near a month boundary can land in the neighbouring month against the local date its own timestamp carries. The document goes to stdout, or to a file with -o. A rates card passed with --rates adds a priced section to the same document.

A revert joins by its quoted subject or by the trailer git itself writes, a fix-forward joins by its Fixes trailer naming the commit it fixes, and a task done twice joins by subject and shared paths to the earlier attempt. The revert and fix-forward joins resolve against the whole read, across month boundaries. The redone join looks only at earlier commits inside the stated month, so a task whose first attempt landed in an earlier month is not reported as redone. Adding two parser commits to the demo, the second repeating the first inside the same month, adds a redone item to the January statement.

```console
$ cd demo
$ echo "parser v1" > parser.py
$ git add .
$ GIT_AUTHOR_DATE="2026-01-19T09:00:00+00:00" GIT_COMMITTER_DATE="2026-01-19T09:00:00+00:00" git commit -q -m "Write the parser"
$ echo "parser v2" > parser.py
$ GIT_AUTHOR_DATE="2026-01-26T09:00:00+00:00" GIT_COMMITTER_DATE="2026-01-26T09:00:00+00:00" git commit -q -am "Write the parser"
$ cd ..
$ muda statement --month 2026-01 demo
{
  "month": "2026-01",
  "window": {
    "from": "2026-01-01",
    "to": "2026-02-01"
  },
  "commits_read": 4,
  "merges_read": 0,
  "causes": [
    {
      "cause": "7b5cc76ab7533dcbecb076996b9ebbbceddd4f19",
      "items": [
        {
          "sha": "b2d53b23e15ec4ea0b6545f4794ef38d55024b83",
          "class": "revert",
          "join": "revert subject"
        }
      ]
    },
    {
      "cause": "67bf0a26e7049e5dcb0787874fb4921d50e3ea54",
      "items": [
        {
          "sha": "8c4330b91cb23a017b33f4a69279474a0482752c",
          "class": "redone",
          "join": "redone task"
        }
      ]
    }
  ],
  "unjoined": [],
  "totals": {
    "items": 2,
    "per_class": {
      "revert": 1,
      "fix-forward": 0,
      "redone": 1
    },
    "per_cause": {
      "7b5cc76ab7533dcbecb076996b9ebbbceddd4f19": 1,
      "67bf0a26e7049e5dcb0787874fb4921d50e3ea54": 1
    },
    "unjoined": 0
  }
}
```

With -o the document is written through a sibling temporary file and replaced into place. An output path inside the repository being read is refused, and nothing is written.

```console
$ muda statement --month 2026-01 -o demo/out.json demo
error, muda writes nothing inside the repository it reads
```

A rates card is a small JSON file naming a currency of three letters and a rate for each of the three classes. Pricing counts only the joined items, exact in minor units, and the priced section rides beside the counts in the same document. This run prices February, a month with no items in its window, so the priced form shows at zero.

```console
$ cat > rates.json <<'EOF'
{"currency": "USD", "per_item": {"revert": "10.00", "fix-forward": "5.00", "redone": "2.50"}}
EOF
$ muda statement --month 2026-02 --rates rates.json demo
{
  "month": "2026-02",
  "window": {
    "from": "2026-02-01",
    "to": "2026-03-01"
  },
  "commits_read": 4,
  "merges_read": 0,
  "causes": [],
  "unjoined": [],
  "totals": {
    "items": 0,
    "per_class": {
      "revert": 0,
      "fix-forward": 0,
      "redone": 0
    },
    "per_cause": {},
    "unjoined": 0
  },
  "priced": {
    "currency": "USD",
    "items_priced": 0,
    "per_class": {
      "revert": {
        "items": 0,
        "rate": "10.00",
        "amount": "0.00"
      },
      "fix-forward": {
        "items": 0,
        "rate": "5.00",
        "amount": "0.00"
      },
      "redone": {
        "items": 0,
        "rate": "2.50",
        "amount": "0.00"
      }
    },
    "per_cause": [],
    "total": "0.00"
  }
}
```

The same card over January prices that statement's two joined items, the revert at 10.00 and the redone task at 2.50, for a total of 12.50 in the priced section.

## Status

The statement command is complete at its contracted scope and runs as a Rust binary, with the Python of the first two rounds standing as its behavioral spec. The statement bills each item to the commit that caused it. Joining causes onward to the instruction, prompt, or agent behind the commit is not built yet. A round counts only when a full cycle of work, audit, review, red team, and approval has closed.

## License

MIT. See the [LICENSE](LICENSE) file.
