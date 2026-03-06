from __future__ import annotations

import argparse

from yt_lootbox.config import load_settings


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="YouTube lootbox engagement pipeline")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("scrape", help="Scrape channels/videos/comments into SQLite")
    sub.add_parser("metrics", help="Compute derived engagement metrics")
    sub.add_parser("analysis-loot", help="Run lootbox vs non-lootbox analysis")
    sub.add_parser("analysis-lockdown", help="Run pre-lockdown vs lockdown analysis")
    return parser


def main() -> None:
    parser = _build_parser()
    args = parser.parse_args()
    settings = load_settings()

    if args.command == "scrape":
        print(f"TODO: implement scrape stage (channels={len(settings.channels)})")
    elif args.command == "metrics":
        print(f"TODO: implement metrics stage (db={settings.db_path})")
    elif args.command == "analysis-loot":
        print("TODO: implement lootbox analysis stage")
    elif args.command == "analysis-lockdown":
        print("TODO: implement lockdown analysis stage")
    else:
        parser.error("Unknown command")
