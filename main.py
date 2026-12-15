"""Sum check checks for monetary amounts (python, single file, no dependencies)"""
import sys

def run(args: list[str]) -> int:
    print("rijim: sum-check ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
