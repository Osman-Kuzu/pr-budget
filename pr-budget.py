import subprocess, sys
from pathlib import Path

def main():
    if len(sys.argv) != 3:
        print("usage: python pr-budget.py <dir> <max-lines>", file=sys.stderr)
        return 2
    root = Path(sys.argv[1])
    limit = int(sys.argv[2])
    r = subprocess.run(["git", "diff", "--numstat", "main"], cwd=root, capture_output=True, text=True)
    if r.returncode != 0:
        r = subprocess.run(["git", "diff", "--numstat", "HEAD"], cwd=root, capture_output=True, text=True)
    added = 0
    for line in r.stdout.splitlines():
        parts = line.split("\t")
        if len(parts) >= 1 and parts[0].isdigit():
            added += int(parts[0])
    print(f"added: {added}")
    print(f"limit: {limit}")
    if added > limit:
        print("pr-budget: over")
        return 1
    print("pr-budget: ok")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
