# Briefing

This page is for a reviewer who has ten minutes. It states the problem muda answers, how it answers it, and what a real run shows. Every command below was run for this page, and the example output is committed so you can compare yours byte for byte.

## The problem

An agent run ends when the session ends. A change that is reverted a week later looks the same in a session log as a change that ships and stays. The cost of the first one shows up in git, as a revert, a follow-up fix, or the same task done again, and nothing ties that cost back to the commit or the instruction that caused it.

## Why it matters

Rework is paid for twice, once for the work that was undone and once for the work that redid it. When it is not attributed, the only visible signal is that a month was busy. When it is attributed to a cause, a team can see which commits keep coming back and judge a change to an agent setup by whether the rework it causes goes down.

## The mechanism

Muda reads the commits reachable from the checked out HEAD of one repository and counts a commit in the UTC month its author timestamp falls in. For each non-merge commit in the stated month it tests four rules in a fixed order and the first match decides.

| Class | Signal | Cause is joined to |
|---|---|---|
| revert | A This reverts commit trailer, or a subject of the form Revert "subject" | The commit the trailer or the quoted subject names |
| fix-forward | A Fixes trailer naming a commit | The commit the trailer names |
| redone | The same subject as an earlier commit in the same month, with a shared path | The earliest matching commit in the month |

Each item names its join on the item. An item whose cause cannot be named is listed under unjoined with the reason, and it is never priced and never dropped. A rates card passed with --rates adds a priced section, computed in exact minor units. The full grammar is in [GUIDE.md](GUIDE.md) and the wire format is in [FORMATS.md](FORMATS.md).

## A run you can repeat

The history is built by [examples/rework-statement.sh](../examples/rework-statement.sh) in a temporary directory, so nothing is written inside the repository. It holds six commits in March 2026.

| Date | Commit subject | What it is |
|---|---|---|
| 2026-03-02 | Add the export button | The cause of two items |
| 2026-03-04 | Count the third column, with a Fixes trailer naming the first commit | A fix-forward that joins |
| 2026-03-09 | Revert "Add the export button" | A revert that joins by its quoted subject |
| 2026-03-16 | Write the parser | The cause of one item |
| 2026-03-23 | Write the parser | The same task done again |
| 2026-03-25 | Count the fourth column, with a Fixes trailer naming a sha that is not in the history | A fix-forward that cannot be joined |

From the repository root, build the binary and run the example.

```console
$ cargo build --quiet
$ sh examples/rework-statement.sh | cmp - examples/rework-statement.out && echo same
same
```

The statement reports four items, three of them joined to two causes and one unjoined.

```console
$ sh examples/rework-statement.sh | grep -E '"(class|reason|total)"'
          "class": "fix-forward",
          "class": "revert",
          "class": "redone",
      "class": "fix-forward",
      "reason": "the trailer names no commit in the read, 0123456789abcdef0123456789abcdef01234567"
    "total": "26.50"
```

The total is 26.50 dollars from the committed rates card. That is 15.00 for the revert, 7.50 for the joined fix-forward and 4.00 for the repeated task. The unjoined fix-forward is counted in the totals but carries no price, so the card never charges a guessed cause. The first commit is billed 22.50 across two items, and the first parser commit is billed 4.00.

![The statement classes, the unjoined reason, and the priced total](media/muda-rework-statement-light.svg)

Because the dates, the author and the committer are pinned, the shas are the same on every run, and the two runs made for this page were byte equal.

## The write guard

Muda writes nothing inside the repository it reads. Asked to put its output inside that repository it refuses. The first command below was run against a one commit repository named r, and the second wrote a file outside it.

```console
$ muda statement --month 2026-02 r -o r/out.json
error, muda writes nothing inside the repository it reads
$ echo $?
1
$ muda statement --month 2026-02 r -o out.json
$ echo $?
0
```

## Speed

[PERFORMANCE.md](PERFORMANCE.md) holds the hosted runner figures, and this page does not restate them. As a check that the harness runs, the command below was run on the machine that built this page, an Apple M3 Max with git 2.39.5, in a release build. The machine was busy with other builds at the time, with a load average above 80, so the numbers are not a benchmark and are not comparable with the hosted ones.

```console
$ cargo build --release --locked
$ python3 scripts/bench.py --commits 500 --json
```

Two runs on that busy machine reported a median statement time of 413.88 ms and 376.97 ms for 500 commits. Use the hosted figures for any claim about speed.

## Limits

- Only commits reachable from the checked out HEAD are read, so work that lives only on unmerged branches is not seen.
- A shallow clone cannot join a cause that lies beyond its depth, so CI should fetch the full history.
- The join stops at the commit. Joining a commit onward to the instruction or agent behind it is not built.
- A task done twice is found only when both attempts fall in the stated month and share a subject and a path.

Where to go next. The [README](../README.md) has the install steps and the first run, [GUIDE.md](GUIDE.md) has every flag, and [FAQ.md](FAQ.md) answers the questions that come up most.
