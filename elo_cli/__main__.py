"""Allow ``python -m elo_cli`` to run the calculator."""

import sys

from elo_cli.cli import main

if __name__ == "__main__":
    sys.exit(main())
