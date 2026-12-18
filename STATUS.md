# STATUS

## What was built

A local-first Python command-line tool that calculates expected scores and
updated Elo ratings from chess match results. Intended for small chess clubs who
currently track rating changes by hand.

Files:
- `elo_cli/__init__.py` — package marker
- `elo_cli/__main__.py` — enables `python3 -m elo_cli`
- `elo_cli/calc.py` — expected score, actual score, rating update math
- `elo_cli/storage.py` — local JSON storage for players and match history
- `elo_cli/cli.py` — argparse CLI with add-player, record, ratings, expected, history
- `tests/test_calc.py` — calculation unit tests
- `tests/test_storage.py` — storage unit tests
- `tests/test_cli.py` — CLI integration tests
- `README.md` — usage guide with copy-paste commands, credits Asdale Dynamics, LLC
- `docs/usage.md` — step-by-step beginner guide
- `docs/formula.md` — Elo formula explanation with worked example
- `docs/storage.md` — JSON storage format and privacy notes
- `LICENSE` — MIT License, Copyright (c) 2026 Asdale Dynamics, LLC
- `idea.md` — problem / who / today / alternatives / verdict
- `STATUS.md` — this file

## How to run it

Requires Python 3.8+. No external packages.

```bash
cd chess-elo-calculator-cli
python3 -m elo_cli --help
python3 -m elo_cli --file club.json add-player "Ada" --rating 1400
python3 -m elo_cli --file club.json add-player "Bob" --rating 1200
python3 -m elo_cli --file club.json record "Ada" "Bob" 1-0
python3 -m elo_cli --file club.json ratings
python3 -m elo_cli --file club.json expected "Ada" "Bob"
python3 -m elo_cli --file club.json history
```

## Verification results

- `python3 -m pytest` — 29 passed, 0 failed
- Manual end-to-end CLI exercise — add-player, record, ratings, expected, history all work correctly
- Known Elo check: two 1200 players, White wins 1-0, K=32 -> White 1216, Black 1184 (verified)

## Known gaps

- No `pyproject.toml` / `setup.py`; the tool is run as `python3 -m elo_cli` rather than installed as a console script.
- Ratings use Python's banker's rounding for exact .5 cases; this rarely matters in practice.
- Only one K-factor per match; no per-player or per-club K-factor configuration.
- No graphical interface; command-line only.

## Credit

Published by Asdale Dynamics, LLC (Indiana, formed October 2026). MIT License.
Copyright (c) 2026 Asdale Dynamics, LLC.
