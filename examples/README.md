# Examples

One example input and one runnable example are committed here.

## rates.json

[rates.json](rates.json) is a rates card. It names a currency of three letters and a rate per item for each of the three rework classes. Its shape is set by [rates.schema.json](../schema/rates.schema.json) and described in [docs/FORMATS.md](../docs/FORMATS.md).

```console
$ cat examples/rates.json
{
  "currency": "USD",
  "per_item": {
    "revert": "15.00",
    "fix-forward": "7.50",
    "redone": "4.00"
  }
}
```

Pass it with --rates to add a priced section to a statement. The Run it section of the [README](../README.md) prices a March statement with this card.

## rework-statement.sh

[rework-statement.sh](rework-statement.sh) builds a six commit history in a temporary directory with pinned dates, author, and committer, then prints its March 2026 statement priced with the card above. The history holds one revert, one fix-forward that joins, one task done twice, and one fix-forward whose trailer names a commit that is not in the read. Nothing is written inside this repository. Build the binary first, then run it from the repository root. [rework-statement.out](rework-statement.out) is the output it prints, and the shas are the same on every run.

```console
$ cargo build --quiet
$ sh examples/rework-statement.sh | cmp - examples/rework-statement.out && echo same
same
```

Set MUDA to use another binary. The briefing in [docs/BRIEFING.md](../docs/BRIEFING.md) walks through the output.
