"""Aggregate synthetic HTTP method and status records locally."""

import argparse
from collections import Counter
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--errors-only", action="store_true", help="Count only 4xx and 5xx responses")
    args = parser.parse_args()
    records = json.loads(args.input.read_text())
    if not isinstance(records, list) or not all(
        isinstance(row, dict) and row.get("method") in ("GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS")
        and type(row.get("status")) is int and 100 <= row["status"] <= 599 for row in records
    ):
        parser.error("expected an HTTP method and integer status from 100 through 599")
    if args.errors_only:
        records = [row for row in records if row["status"] >= 400]
    classes = Counter(f"{row['status'] // 100}xx" for row in records)
    methods = Counter(row["method"] for row in records)
    print(json.dumps({
        "requests": len(records), "status_classes": dict(sorted(classes.items())),
        "methods": dict(sorted(methods.items())),
    }, indent=2))


if __name__ == "__main__":
    main()
