"""Operator CLI for ad-hoc backfills."""

import argparse

# TODO: accept a date range on the command line


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("series")
    # FIXME: refuse to run without an explicit confirmation flag
    args = parser.parse_args()
    print(f"backfilling {args.series}")


if __name__ == "__main__":
    main()
