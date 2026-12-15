# rijim

Use rijim when you want sum check on monetary amounts to fail loudly in CI instead of quietly in production.

Sum check checks for monetary amounts (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## The problem

What goes wrong in practice: currencies have different minor units: JPY has none, KWD has three; and separately, a symbol like $ is shared by many currencies.

## Quick start

```sh
python -m rijim sample.money
```

From code:

```python
from main import run

code = run(["--json", "sample.money"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## Checks

- Splitting an amount three ways must place the leftover cent somewhere.
- ISO 4217 codes change when currencies are redenominated.
- Rounding rules (half-even vs half-up) change totals.
- Floating-point arithmetic cannot represent most decimal cents exactly.

## Setup

```sh
pip install git+https://github.com/tahuq/rijim
```

Zero dependencies; requires Python 3.10 or newer.

## Command-line options

| Option | Effect |
|---|---|
| `--json` | emit a JSON array of findings |
| `--stop` | halt after the first failing check |
| `--no-output` | only the exit status matters |
| `--first N` | check only the first N amounts |
| `--from-stdin` | take input on standard input |

## Not supported

No automatic repair of broken amounts; they are listed instead.

## Reporting issues

Please paste the exact input; most bugs are edge cases.

## Reference

Currencies have different minor units: JPY has none, KWD has three. A symbol like $ is shared by many currencies. Splitting an amount three ways must place the leftover cent somewhere. ISO 4217 codes change when currencies are redenominated. Rounding rules (half-even vs half-up) change totals. Floating-point arithmetic cannot represent most decimal cents exactly.

## Example run

```
[WARN] rijim amount=1 currencies have different minor units: JPY has none, KWD has
[OK] rijim amount=2 a symbol like $ is shared by many currencies
[OK] rijim amount=3 splitting an amount three ways must place the leftover cent 
[OK] rijim amount=4 ISO 4217 codes change when currencies are redenominated
[WARN] rijim amount=5 rounding rules (half-even vs half-up) change totals
[OK] rijim amount=6 floating-point arithmetic cannot represent most decimal cent
[OK] rijim amount=7 currencies have different minor units: JPY has none, KWD has
[OK] rijim amount=8 a symbol like $ is shared by many currencies
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Results on stdout, errors on stderr. Unclear input is flagged rather than interpreted. Fails closed; options open it up.

## Releases

- No release yet.
