"""Tests for Elo calculation logic."""

from elo_cli.calc import (
    actual_score,
    compute_match,
    expected_score,
    round_rating,
    update_rating,
)


def test_expected_score_equal_ratings():
    assert expected_score(1200, 1200) == 0.5


def test_expected_score_higher_rated_favored():
    ea = expected_score(1400, 1200)
    assert 0.5 < ea < 1.0


def test_expected_score_lower_rated_underdog():
    ea = expected_score(1000, 1200)
    assert 0.0 < ea < 0.5


def test_expected_score_extreme_gap():
    ea = expected_score(2800, 1000)
    assert ea > 0.99


def test_actual_score_win():
    assert actual_score("1-0") == 1.0
    assert actual_score("1") == 1.0
    assert actual_score("w") == 1.0
    assert actual_score("win") == 1.0


def test_actual_score_loss():
    assert actual_score("0-1") == 0.0
    assert actual_score("0") == 0.0
    assert actual_score("l") == 0.0
    assert actual_score("loss") == 0.0


def test_actual_score_draw():
    assert actual_score("1/2-1/2") == 0.5
    assert actual_score("0.5") == 0.5
    assert actual_score("d") == 0.5
    assert actual_score("draw") == 0.5


def test_actual_score_invalid():
    try:
        actual_score("maybe")
        assert False, "expected ValueError"
    except ValueError:
        pass


def test_update_rating_win_gains():
    new = update_rating(1200, 0.5, 1.0, 32)
    assert new == 1216


def test_update_rating_loss_loses():
    new = update_rating(1200, 0.5, 0.0, 32)
    assert new == 1184


def test_update_rating_draw_no_change_when_expected_half():
    new = update_rating(1200, 0.5, 0.5, 32)
    assert new == 1200


def test_round_rating():
    assert round_rating(1216.4) == 1216
    assert round_rating(1216.5) == 1216  # banker's rounding
    assert round_rating(1216.6) == 1217


def test_compute_match_structure():
    c = compute_match(1200, 1200, "1-0", 32)
    assert c["white_after"] == 1216
    assert c["black_after"] == 1184
    assert c["white_change"] == 16
    assert c["black_change"] == -16
    assert c["expected_white"] == 0.5
    assert c["actual_white"] == 1.0
