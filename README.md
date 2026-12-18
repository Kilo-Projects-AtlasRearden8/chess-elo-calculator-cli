# Chess Elo Calculator CLI

A tiny, local-first Python command-line tool that calculates expected scores and
updated Elo ratings from chess match results. Designed for small chess clubs who
currently track rating changes by hand on paper or in a spreadsheet.

All data stays on your machine in a single JSON file. Nothing is uploaded, and no
account is required.

## Who this is for

Chess club organizers, tournament directors, and casual players who run small
rated events and want a fast, dependable way to update player ratings after each
match without recomputing everything by hand.

## Features

- Calculate expected score and updated Elo rating from a match result.
- Store players and match history in a local JSON file.
- Add players, record matches, list ratings, show expected scores, and view
  history from the command line.
- Works entirely offline. No account, no internet, no data leaves your machine.
- Default K-factor of 32, adjustable per match with `--k`.
- 29 automated tests that run offline with `pytest`.
- MIT licensed, published by Asdale Dynamics, LLC.

## Install and run

You need Python 3.8 or newer. No external packages are required.

```bash
# Clone or unzip this folder, then open a terminal inside it:
cd chess-elo-calculator-cli

# Run the calculator as a module:
python3 -m elo_cli --help
```

There is nothing to install with pip. The tool is a single Python package that
you run directly.

## Usage

All commands store data in a local JSON file (default: `elo_data.json` in the
current folder). Copy and paste these commands to try it out.

### Add players

```bash
python3 -m elo_cli --file club.json add-player "Ada" --rating 1400
python3 -m elo_cli --file club.json add-player "Bob" --rating 1200
python3 -m elo_cli --file club.json add-player "Cid" --rating 1200
```

The `--rating` flag is optional and defaults to `1200`.

### Record a match result

Record a result from White's point of view. `1-0` means White wins, `0-1` means
Black wins, and `1/2-1/2` is a draw.

```bash
python3 -m elo_cli --file club.json record "Ada" "Bob" 1-0
python3 -m elo_cli --file club.json record "Bob" "Cid" 1/2-1/2
python3 -m elo_cli --file club.json record "Cid" "Ada" 0-1
```

Each match updates both players' ratings and appends the result to match
history.

### Show current ratings

```bash
python3 -m elo_cli --file club.json ratings
```

Players are listed highest rating first.

### Show expected score for a pairing

Before a match, see how the model expects it to go:

```bash
python3 -m elo_cli --file club.json expected "Ada" "Bob"
```

### Show match history

```bash
python3 -m elo_cli --file club.json history
```

### Use a different data file

```bash
python3 -m elo_cli --file /path/to/my_club.json ratings
```

## How the math works

For players A (rating `Ra`) and B (rating `Rb`):

- Expected score for A: `E = 1 / (1 + 10^((Rb - Ra) / 400))`
- Actual score `S`: `1` for a win, `0.5` for a draw, `0` for a loss
- New rating: `R' = R + K * (S - E)`

The default K-factor is `32`. Pass `--k` to `record` to use a different value,
for example `--k 24` for a more established club.

See `docs/formula.md` for a worked example and `docs/storage.md` for details on
the JSON file format.

## Credit

This tool is published by **Asdale Dynamics, LLC** (Indiana, formed October
2026), a beginner-friendly AI education and practical tools company founded by
Dylan Asdale, registered nurse turned AI author. Learn more at
dylanasdale.github.io and in _The Massive AI Manual_.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See the `LICENSE` file.
