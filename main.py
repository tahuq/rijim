"""Sum check checks for monetary amounts (python, single file, no dependencies)"""
import argparse
import json
import sys
from decimal import Decimal, InvalidOperation


def check_line(text):
    """A line reads `a b c = total`. Return an error message or None."""
    left, sep, right = text.partition("=")
    if not sep:
        return "no '=' with a stated total"
    try:
        parts = [Decimal(tok) for tok in left.split()]
        stated = Decimal(right.strip())
    except InvalidOperation:
        return "amount is not a decimal number"
    if not parts:
        return "no amounts before '='"
    actual = sum(parts, Decimal(0))
    if actual != stated:
        return f"amounts add up to {actual}, stated total is {stated}"
    return None


def check(lines):
    findings = []
    rows = [(n, l) for n, l in enumerate(lines, 1) if l.strip() and not l.lstrip().startswith("#")]
    for number, text in rows:
        message = check_line(text)
        if message:
            findings.append({"line": number, "text": text.strip(), "message": message})
    return findings


def run(args: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="rijim", description="Verify that amounts add up to the stated total.")
    parser.add_argument("path")
    try:
        opts = parser.parse_args(args)
    except SystemExit as exc:
        return exc.code if isinstance(exc.code, int) else 2
    try:
        with open(opts.path, encoding="utf-8") as handle:
            lines = handle.read().splitlines()
    except (OSError, UnicodeDecodeError) as exc:
        print(f"rijim: cannot read {opts.path}: {exc}", file=sys.stderr)
        return 2
    findings = check(lines)
    for item in findings:
        print(f"[FAIL] rijim line={item['line']} {item['message']}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
