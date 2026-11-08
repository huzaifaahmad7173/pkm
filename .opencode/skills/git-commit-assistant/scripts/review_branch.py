import re
import subprocess
import sys

BASE_RE = re.compile(r"^[A-Za-z0-9._/][A-Za-z0-9._/~^-]*$")


def fail(message: str) -> None:
    print(message, file=sys.stderr)
    sys.exit(2)


def main() -> None:
    args = sys.argv[1:]
    stat = "--stat" in args
    args = [arg for arg in args if arg != "--stat"]

    if len(args) != 1:
        fail("usage: review_branch.py <base-branch> [--stat]")

    base = args[0]
    if not BASE_RE.fullmatch(base) or ".." in base:
        fail(f"invalid base branch: {base}")

    check = subprocess.run(
        ["git", "rev-parse", "--verify", "--quiet", f"{base}^{{commit}}"],
        capture_output=True,
        text=True,
    )
    if check.returncode != 0:
        fail(f"unknown base branch: {base}")

    command = ["git", "--no-pager", "diff"]
    if stat:
        command.append("--stat")
    command.append(f"{base}...HEAD")
    subprocess.run(command, check=True)


if __name__ == "__main__":
    main()
