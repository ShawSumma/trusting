from __future__ import annotations

import subprocess
import sys

type ExitCode = int


def main() -> ExitCode:
    compiler: str = sys.argv[1]
    source: str = sys.argv[2]
    with open(source) as file:
        text: str = file.read()
    return subprocess.run([sys.executable, compiler, text], check=False).returncode


if __name__ == "__main__":
    sys.exit(main())
