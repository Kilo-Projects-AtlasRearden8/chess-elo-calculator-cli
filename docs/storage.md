# Local JSON storage format

The Chess Elo Calculator CLI is local-first. All your club's data lives in one
plain JSON file on your computer. Nothing is uploaded, and no account or cloud
service is involved.

## Choosing the data file

Use the `--file` option to pick where data is stored:

```bash
python3 -m elo_cli --file club.json add-player "Ada" --rating 1400
```

If you omit `--file`, the tool uses `elo_data.json` in the current folder. You
can keep separate files for different clubs, seasons, or events:

```bash
python3 -m elo_cli --file spring.json ratings
python3 -m elo_cli --file fall.json ratings
```

Each file is completely independent.

## The JSON structure

The data file looks like this:

```json
{
  "players": {
    "Ada": 1408,
    "Bob": 1192,
    "Cid": 1200
  },
  "matches": [
    {
      "white": "Ada",
      "black": "Bob",
      "result": "1-0",
      "k_factor": 32,
      "white_before": 1400,
      "black_before": 1200,
      "white_after": 1408,
      "black_after": 1192,
      "white_change": 8,
      "black_change": -8
    }
  ]
}
```

### `players`

A mapping of player names to their current whole-number ratings. Names are
stored exactly as you type them, so "Ada" and "ada" are treated as different
players.

### `matches`

A list of every match recorded in this file, newest appended at the end. Each
match entry records:

- `white` — the White player's name
- `black` — the Black player's name
- `result` — the result string you entered (`1-0`, `0-1`, or `1/2-1/2`)
- `k_factor` — the K-factor used (default `32`)
- `white_before` / `black_before` — ratings before the match
- `white_after` / `black_after` — ratings after the match
- `white_change` / `black_change` — the points gained or lost

## Backing up your data

Because everything is in one file, backups are simple: copy the `.json` file to
another folder, a USB drive, or cloud storage. If you ever lose the file, the
ratings and match history in it are gone too, so keep a copy if your club's
ratings matter.

## Editing the file by hand

The file is plain text, so you can open it in any text editor. If you edit it
by hand, keep it valid JSON (quotes around names and strings, commas between
items, no trailing commas). The tool will refuse to load a malformed file and
show an error instead.

## Portability

Because the data is standard JSON, you could write your own scripts to read it,
export it to a spreadsheet, or build a website on top of it. The format is
intentionally simple so you are never locked in.

## Privacy

No player names, ratings, or match results ever leave your computer. This tool
does not phone home, does not track usage, and does not require an internet
connection.

This tool is published by Asdale Dynamics, LLC as beginner-friendly, local-first,
tested software.
