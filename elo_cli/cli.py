"""Command-line interface for the chess Elo calculator."""

import argparse
import sys

from elo_cli.storage import ClubStore


def build_parser():
    parser = argparse.ArgumentParser(
        prog="elo",
        description="Calculate expected scores and updated Elo ratings from "
                    "match results. Local-first: all data stays in a JSON file.",
    )
    parser.add_argument(
        "--file",
        default="elo_data.json",
        help="Path to the local JSON data file (default: elo_data.json)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add-player", help="Add a player with an optional starting rating.")
    p_add.add_argument("name", help="Player name")
    p_add.add_argument("--rating", type=int, default=1200, help="Starting rating (default: 1200)")

    p_record = sub.add_parser("record", help="Record a match result and update ratings.")
    p_record.add_argument("white", help="White player name")
    p_record.add_argument("black", help="Black player name")
    p_record.add_argument("result", help="Result from White's view: 1-0, 0-1, or 1/2-1/2")
    p_record.add_argument("--k", type=int, default=32, help="K-factor (default: 32)")

    sub.add_parser("ratings", help="Show all players and ratings, sorted by rating.")

    p_expected = sub.add_parser("expected", help="Show expected score for a pairing.")
    p_expected.add_argument("a", help="Player A name")
    p_expected.add_argument("b", help="Player B name")

    sub.add_parser("history", help="Show recorded match history.")

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    store = ClubStore(args.file)

    if args.command == "add-player":
        rating = store.add_player(args.name, args.rating)
        print(f"Added {args.name} with rating {rating}.")

    elif args.command == "record":
        try:
            c = store.record_match(args.white, args.black, args.result, args.k)
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
        print(
            f"Recorded {args.white} vs {args.black}: {args.result} "
            f"({args.white} {c['actual_white']} - {c['actual_black']} {args.black})."
        )
        print(
            f"  {args.white}: {c['white_before']} -> {c['white_after']} "
            f"({c['white_change']:+d})"
        )
        print(
            f"  {args.black}: {c['black_before']} -> {c['black_after']} "
            f"({c['black_change']:+d})"
        )

    elif args.command == "ratings":
        if not store.players:
            print("No players yet. Add one with: elo add-player <name>")
            return 0
        print("Player ratings (highest first):")
        print(f"{'Name':<20} {'Rating':>8}")
        print("-" * 30)
        for name, rating in store.ratings_sorted():
            print(f"{name:<20} {rating:>8}")

    elif args.command == "expected":
        ra = store.get_rating(args.a)
        rb = store.get_rating(args.b)
        if ra is None:
            print(f"Error: unknown player {args.a}", file=sys.stderr)
            return 1
        if rb is None:
            print(f"Error: unknown player {args.b}", file=sys.stderr)
            return 1
        from elo_cli.calc import expected_score
        ea = expected_score(ra, rb)
        eb = 1.0 - ea
        print(f"Expected score: {args.a} {ea:.3f} - {eb:.3f} {args.b}")
        print(f"  {args.a}: {ra}  {args.b}: {rb}")

    elif args.command == "history":
        if not store.matches:
            print("No matches recorded yet.")
            return 0
        print("Match history:")
        print(f"{'White':<16} {'Black':<16} {'Result':<10} {'W->':>5} {'B->':>5}")
        print("-" * 60)
        for m in store.matches:
            print(
                f"{m['white']:<16} {m['black']:<16} {m['result']:<10} "
                f"{m['white_after']:>5} {m['black_after']:>5}"
            )

    return 0


if __name__ == "__main__":
    sys.exit(main())
