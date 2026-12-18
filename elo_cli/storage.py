"""Local JSON storage for players and match history."""

import json
from pathlib import Path

from elo_cli.calc import compute_match


class ClubStore:
    """Persist players and matches to a local JSON file."""

    def __init__(self, path="elo_data.json"):
        self.path = Path(path)
        self.players = {}
        self.matches = []
        self._load()

    def _load(self):
        if not self.path.exists():
            self.players = {}
            self.matches = []
            return
        with self.path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        self.players = {str(k): int(v) for k, v in data.get("players", {}).items()}
        self.matches = list(data.get("matches", []))

    def save(self):
        data = {"players": self.players, "matches": self.matches}
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def add_player(self, name, rating=1200):
        name = str(name).strip()
        if not name:
            raise ValueError("Player name must not be empty")
        self.players[name] = int(rating)
        self.save()
        return self.players[name]

    def get_rating(self, name):
        return self.players.get(str(name))

    def list_players(self):
        return dict(self.players)

    def record_match(self, white, black, result, k_factor=32):
        white = str(white).strip()
        black = str(black).strip()
        rw = self.players.get(white)
        rb = self.players.get(black)
        if rw is None:
            raise ValueError(f"Unknown player: {white}")
        if rb is None:
            raise ValueError(f"Unknown player: {black}")
        if white == black:
            raise ValueError("A player cannot play against themselves")

        computation = compute_match(rw, rb, result, k_factor)
        self.players[white] = computation["white_after"]
        self.players[black] = computation["black_after"]
        self.matches.append({
            "white": white,
            "black": black,
            "result": result,
            "k_factor": k_factor,
            "white_before": computation["white_before"],
            "black_before": computation["black_before"],
            "white_after": computation["white_after"],
            "black_after": computation["black_after"],
            "white_change": computation["white_change"],
            "black_change": computation["black_change"],
        })
        self.save()
        return computation

    def ratings_sorted(self):
        return sorted(self.players.items(), key=lambda item: (-item[1], item[0]))
