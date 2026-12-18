"""Elo rating calculations for a small chess club."""

import math


def expected_score(rating_a, rating_b):
    """Expected score for player A against player B.

    E = 1 / (1 + 10^((Rb - Ra) / 400))
    """
    return 1.0 / (1.0 + 10.0 ** ((rating_b - rating_a) / 400.0))


def actual_score(result):
    """Convert a result string to player A's actual score (1, 0.5, or 0).

    Accepts: 1-0/1/w/win (A wins), 0-1/0/l/loss (A loses),
    1/2-1/2/0.5/d/draw (draw).
    """
    result = str(result).strip().lower()
    if result in ("1-0", "1", "w", "win"):
        return 1.0
    if result in ("0-1", "0", "l", "loss"):
        return 0.0
    if result in ("1/2-1/2", "0.5", "1/2", "d", "draw"):
        return 0.5
    raise ValueError(f"Unknown result: {result!r}")


def update_rating(rating, expected, actual, k_factor=32):
    """Return updated rating after one match: R' = R + K(S - E)."""
    return rating + k_factor * (actual - expected)


def round_rating(value):
    """Round a rating to the nearest integer."""
    return int(round(value))


def compute_match(rating_white, rating_black, result, k_factor=32):
    """Compute expected scores and updated ratings for one match.

    Returns a dict with before/after ratings and expected/actual scores.
    """
    ea = expected_score(rating_white, rating_black)
    eb = 1.0 - ea
    sa = actual_score(result)
    sb = 1.0 - sa
    new_white = round_rating(update_rating(rating_white, ea, sa, k_factor))
    new_black = round_rating(update_rating(rating_black, eb, sb, k_factor))
    return {
        "white_before": rating_white,
        "black_before": rating_black,
        "expected_white": ea,
        "expected_black": eb,
        "actual_white": sa,
        "actual_black": sb,
        "k_factor": k_factor,
        "white_after": new_white,
        "black_after": new_black,
        "white_change": new_white - rating_white,
        "black_change": new_black - rating_black,
    }
