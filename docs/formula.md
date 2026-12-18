# How the Elo rating formula works

This document explains the math behind the Chess Elo Calculator CLI in plain,
step-by-step English. No advanced math background is needed.

## The big idea

An Elo rating is a single number that estimates a player's strength. When two
players face off, the formula predicts how likely each is to win. After the game,
the winner gains rating points and the loser loses the same number of points.
How many points change hands depends on how surprising the result was.

If a strong player beats a weak player, few points move because the result was
expected. If a weak player beats a strong player, many points move because the
result was a surprise.

## The two parts of the calculation

Every match uses two numbers:

1. The **expected score** before the game.
2. The **actual score** after the game.

### Step 1: Expected score

For player A with rating `Ra` against player B with rating `Rb`, the expected
score for A is:

```
E = 1 / (1 + 10^((Rb - Ra) / 400))
```

The result is always between 0 and 1. It represents the score the model expects
A to achieve: 1 for a certain win, 0.5 for an even match, 0 for a certain loss.

### Step 2: Actual score

After the game, A's actual score `S` is:

- `1` if A won
- `0.5` if the game was a draw
- `0` if A lost

### Step 3: New rating

The new rating is:

```
R' = R + K * (S - E)
```

`K` is the K-factor, which controls how fast ratings change. This tool uses `K
= 32` by default. A larger K makes ratings swing more after each game.

The change is `K * (S - E)`:

- If A performs better than expected (`S > E`), the change is positive.
- If A performs worse than expected (`S < E`), the change is negative.
- If A performs exactly as expected (`S == E`), the rating does not change.

The same points are subtracted from B, so the total number of rating points in
the club stays roughly constant.

## Worked example

Ada is rated 1400 and Bob is rated 1200. They play, and Ada wins.

### Expected score for Ada

```
Rb - Ra = 1200 - 1400 = -200
-200 / 400 = -0.5
10^(-0.5) ≈ 0.316
1 + 0.316 = 1.316
E = 1 / 1.316 ≈ 0.760
```

Ada's expected score is about 0.760. Bob's expected score is `1 - 0.760 =
0.240`.

### Actual scores

Ada won, so `S = 1` for Ada and `S = 0` for Bob.

### New ratings with K = 32

Ada:

```
change = 32 * (1 - 0.760) = 32 * 0.240 = 7.68
new rating = 1400 + 7.68 ≈ 1408
```

Bob:

```
change = 32 * (0 - 0.240) = 32 * -0.240 = -7.68
new rating = 1200 - 7.68 ≈ 1192
```

The tool rounds to the nearest whole number, so Ada becomes 1408 and Bob
becomes 1192. You can reproduce this with:

```bash
python3 -m elo_cli --file club.json record "Ada" "Bob" 1-0
```

### What if Bob had won instead?

That would be a surprise. Bob's expected score was only 0.240, so he gains a
lot:

```
Bob change = 32 * (1 - 0.240) = 32 * 0.760 = 24.32
Bob new rating = 1200 + 24 ≈ 1224
Ada change = 32 * (0 - 0.760) = -24.32
Ada new rating = 1400 - 24 ≈ 1376
```

Upsets move ratings quickly. That is by design.

## Draws

When two players draw, each earns an actual score of 0.5. If their ratings are
equal, their expected scores are also 0.5, so neither rating changes. If one
player is higher rated, the higher-rated player loses a small amount and the
lower-rated player gains a small amount, because a draw is slightly better than
expected for the underdog.

## Choosing the K-factor

This tool defaults to `K = 32`, which suits active club players whose ratings
should adjust fairly quickly. You can pass a different K-factor with `--k`:

```bash
python3 -m elo_cli --file club.json record "Ada" "Bob" 1-0 --k 24
```

A smaller K makes ratings more stable. A larger K makes them more volatile.
There is no single right choice; pick what fits your club.

## Rounding

Ratings are stored as whole numbers. The tool rounds the computed new rating to
the nearest integer after each match.

## Where to read more

The standard reference for Elo ratings is the original work by Arpad Elo, and
many chess federations publish their own rating regulations. This tool follows
the common `400` divisor and `K * (S - E)` update rule used by most casual
chess clubs.

This tool is published by Asdale Dynamics, LLC as beginner-friendly, local-first,
tested software.
