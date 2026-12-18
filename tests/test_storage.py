"""Tests for local JSON storage."""

import json
from pathlib import Path

from elo_cli.storage import ClubStore


def test_add_and_get_player(tmp_path):
    path = tmp_path / "elo.json"
    store = ClubStore(path)
    rating = store.add_player("Ada", 1400)
    assert rating == 1400
    assert store.get_rating("Ada") == 1400


def test_default_rating(tmp_path):
    store = ClubStore(tmp_path / "elo.json")
    assert store.add_player("B") == 1200


def test_empty_name_rejected(tmp_path):
    store = ClubStore(tmp_path / "elo.json")
    try:
        store.add_player("   ")
        assert False, "expected ValueError"
    except ValueError:
        pass


def test_persists_to_json(tmp_path):
    path = tmp_path / "elo.json"
    store = ClubStore(path)
    store.add_player("Ada", 1400)
    store.save()
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["players"]["Ada"] == 1400


def test_reload_preserves_data(tmp_path):
    path = tmp_path / "elo.json"
    store = ClubStore(path)
    store.add_player("Ada", 1400)
    store2 = ClubStore(path)
    assert store2.get_rating("Ada") == 1400


def test_record_match_updates_both(tmp_path):
    store = ClubStore(tmp_path / "elo.json")
    store.add_player("White", 1200)
    store.add_player("Black", 1200)
    c = store.record_match("White", "Black", "1-0", 32)
    assert store.get_rating("White") == 1216
    assert store.get_rating("Black") == 1184
    assert len(store.matches) == 1


def test_unknown_player_rejected(tmp_path):
    store = ClubStore(tmp_path / "elo.json")
    store.add_player("Ada", 1200)
    try:
        store.record_match("Ada", "Maya", "1-0")
        assert False, "expected ValueError"
    except ValueError:
        pass


def test_self_play_rejected(tmp_path):
    store = ClubStore(tmp_path / "elo.json")
    store.add_player("Ada", 1200)
    try:
        store.record_match("Ada", "Ada", "1-0")
        assert False, "expected ValueError"
    except ValueError:
        pass


def test_ratings_sorted(tmp_path):
    store = ClubStore(tmp_path / "elo.json")
    store.add_player("Ada", 1400)
    store.add_player("Bob", 1200)
    store.add_player("Cid", 1400)
    ordered = store.ratings_sorted()
    assert ordered[0][0] in ("Ada", "Cid")
    assert ordered[0][1] == 1400
    assert ordered[-1][1] == 1200
