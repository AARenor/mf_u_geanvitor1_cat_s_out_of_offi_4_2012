"""Write one cat out-of-office line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "I have been sitting in the open suitcase since she left. It smelled like the airport for two days and then it didn't. Your message arrived and is being ignored from inside the suitcase."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    return os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
