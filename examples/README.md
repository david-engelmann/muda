# Examples

One example input is committed here.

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
