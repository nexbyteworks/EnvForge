"""Generate an empty environment template without printing values."""
import argparse
import re
from pathlib import Path


def template(source):
    keys = {}
    for number, line in enumerate(source.splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = re.match(r"^\s*(?:export\s+)?([A-Za-z_][A-Za-z_0-9]*)\s*=", line)
        if not match:
            raise ValueError(f"Unsupported entry on line {number}")
        keys[match[1]] = None
    return "".join(f"{key}=\n" for key in keys)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path, default=Path(".env"))
    args = parser.parse_args()
    try:
        print(template(args.source.read_text(encoding="utf-8-sig")), end="")
    except (OSError, ValueError) as error:
        parser.error(str(error))
