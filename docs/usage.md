# Step-by-step guide to the Chess Elo Calculator CLI

This guide walks you through using the Chess Elo Calculator CLI from the very
first command. It is written for people who are comfortable with a computer but
may never have used a command-line tool before. No programming experience is
required.

## What this tool does

Chess clubs and small tournaments often track player ratings by hand. After
every match someone opens a calculator or a spreadsheet, works out the expected
score, applies the Elo formula, writes down the new ratings, and copies them
into a ledger. It is slow, and it is easy to make an arithmetic mistake that
leads to a dispute later.

This tool replaces that manual work. You type the match result into a short
command, and the tool instantly:

1. Looks up both players' current ratings.
2. Computes the expected score for each player.
3. Applies the Elo rating formula.
4. Saves the updated ratings to a local JSON file.

Nothing is sent over the internet, and no account is needed.

## What you need

- Python 3.8 or newer installed on your computer.
- This folder (`chess-elo-calculator-cli`) unzipped or cloned somewhere you can
  find it.
- A terminal window. On Windows that is Command Prompt or PowerShell. On Mac or
  Linux it is Terminal.

You do not need to install anything with `pip`. There are no external
dependencies.

## Opening a terminal in this folder

The examples below assume your terminal is already inside the
`chess-elo-calculator-cli` folder.

- On Windows, open File Explorer to this folder, click the address bar, type
  `cmd`, and press Enter.
- On Mac, open Terminal, type `cd ` with a trailing space, drag the folder into
  the window, and press Enter.
- On Linux, open Terminal and use `cd /path/to/chess-elo-calculator-cli`.

## Checking that it works

Run the help command:

```bash
python3 -m elo_cli --help
```

You should see a list of available commands: `add-player`, `record`, `ratings`,
`expected`, and `history`. If you see an error saying `python3` is not found,
try `python` instead, or install Python from python.org.

## Your first players

Before you can record matches you need at least two players. Add them with
`add-player`. The `--rating` flag sets a starting rating; it defaults to 1200
if you leave it out.

```bash
python3 -m elo_cli --file club.json add-player "Ada" --rating 1400
python3 -m elo_cli --file club.json add-player "Bob" --rating 1200
python3 -m elo_cli --file club.json add-player "Cid" --rating 1200
```

Each command prints a confirmation line. The `--file club.json` part tells the
tool to store everything in a file named `club.json` in the current folder. You
can name it anything you like.

## Recording your first match

Use the `record` command. Give the White player, the Black player, and the
result from White's point of view:

- `1-0` means White wins.
- `0-1` means Black wins.
- `1/2-1/2` means a draw.

```bash
python3 -m elo_cli --file club.json record "Ada" "Bob" 1-0
```

The output shows both players' old and new ratings:

```
Recorded Ada vs Bob: 1-0 (Ada 1.0 - 0.0 Bob).
  Ada: 1400 -> 1408 (+8)
  Bob: 1200 -> 1192 (-8)
```

The tool also saves the match to history so you can review it later.

## Recording a draw

Draws are common in club chess. Use `1/2-1/2`:

```bash
python3 -m elo_cli --file club.json record "Bob" "Cid" 1/2-1/2
```

When two equally rated players draw, neither rating changes.

## Seeing all current ratings

```bash
python3 -m elo_cli --file club.json ratings
```

The output lists players with the highest rating first:

```
Player ratings (highest first):
Name                   Rating
------------------------------
Ada                      1408
Bob                      1200
Cid                      1200
```

## Checking the expected score before a match

The `expected` command shows how the model expects a pairing to go, based on the
current ratings:

```bash
python3 -m elo_cli --file club.json expected "Ada" "Bob"
```

Output:

```
Expected score: Ada 0.776 - 0.224 Bob
  Ada: 1408  Bob: 1200
```

This means Ada is expected to score about 0.776 out of 1 in that game.

## Reviewing match history

```bash
python3 -m elo_cli --file club.json history
```

This prints every match you have recorded, with the ratings each player had
before and after. It is your audit trail if anyone ever questions a rating.

## Using a different data file

By default the tool uses `elo_data.json` if you omit `--file`. You can keep
separate files for separate clubs or seasons:

```bash
python3 -m elo_cli --file spring_league.json ratings
python3 -m elo_cli --file fall_league.json ratings
```

Each file is independent.

## Common mistakes and fixes

| Problem | Likely cause | Fix |
|---------|--------------|-----|
| `python3: command not found` | Python not on PATH | Try `python` instead, or install Python |
| `unknown player` | Player was not added | Run `add-player` first |
| `A player cannot play against themselves` | Same name for White and Black | Use two different names |
| No output from `ratings` | No players added yet | Add players with `add-player` |

## Where data lives

All data is stored in the JSON file you choose with `--file`. It lives on your
computer only. If you move or delete that file, the ratings go with it, so keep
a backup if the ratings matter to you.

For more detail on the JSON file format, see `docs/storage.md`. For the rating
math, see `docs/formula.md`.

## Getting help

Run `python3 -m elo_cli --help` at any time for a quick reminder of the
commands and options. This tool is published by Asdale Dynamics, LLC as
beginner-friendly, local-first, tested software.

## Running a club evening

Here is a typical workflow for a weekly club night.

### Before the night starts

Make sure you have a data file ready. You can reuse the same file every week so
ratings carry over:

```bash
python3 -m elo_cli --file club.json ratings
```

If any new players showed up, add them first:

```bash
python3 -m elo_cli --file club.json add-player "New Player" --rating 1200
```

A starting rating of 1200 is the common default for an unknown club player.

### During the night

After each finished game, record it right away while the result is fresh:

```bash
python3 -m elo_cli --file club.json record "White name" "Black name" 1-0
```

If you are not sure who had White, just pick an order and be consistent. The
result `1-0` always means the first name listed won.

### At the end of the night

Print the final ratings so everyone can see where they stand:

```bash
python3 -m elo_cli --file club.json ratings
```

You can also print the full history to double-check every result was entered:

```bash
python3 -m elo_cli --file club.json history
```

### Next week

Open the same `club.json` file and the ratings will still be there. Keep that
file somewhere safe, and make an occasional copy as a backup.

## Tips for accurate ratings

- Add every player before recording their first match. The tool cannot update a
  rating for a player it does not know about.
- Be consistent about names. "Bob" and "Robert" would be treated as two
  different players.
- Record draws as `1/2-1/2`, not as wins for one side.
- Use the same K-factor for the whole season unless you have a reason to change
  it. Mixing K-factors makes ratings harder to compare.
- Back up your JSON file regularly. It is the only copy of your club's ratings.

