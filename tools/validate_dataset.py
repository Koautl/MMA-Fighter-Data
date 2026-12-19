#!/usr/bin/env python3
"""Validate the checked-in MMA fighter dataset using only the standard library."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse


FIELD_TYPES = {
    "firstName": str,
    "lastName": str,
    "nickname": str,
    "height": str,
    "weight": str,
    "reach": str,
    "stance": str,
    "record": str,
    "profileUrl": str,
    "dob": str,
    "isPriority": bool,
}
REQUIRED_FIELDS = {"lastName", "height", "weight", "reach", "record", "profileUrl"}


def validate_dataset(payload):
    errors: list[str] = []
    optional_missing: Counter[str] = Counter()
    unknown_markers: Counter[str] = Counter()
    profile_urls: dict[str, int] = {}
    exact_records: dict[str, int] = {}

    if not isinstance(payload, list):
        return ["top-level JSON value must be an array"], optional_missing, unknown_markers

    for index, record in enumerate(payload):
        label = f"record {index + 1}"
        if not isinstance(record, dict):
            errors.append(f"{label}: expected an object")
            continue

        unknown = sorted(set(record) - set(FIELD_TYPES))
        if unknown:
            errors.append(f"{label}: unknown fields: {', '.join(unknown)}")

        for field, expected_type in FIELD_TYPES.items():
            if field not in record or record[field] is None or record[field] == "":
                if field in REQUIRED_FIELDS:
                    errors.append(f"{label}: missing required field '{field}'")
                else:
                    optional_missing[field] += 1
                continue

            value = record[field]
            if not isinstance(value, expected_type):
                errors.append(
                    f"{label}: field '{field}' must be {expected_type.__name__}"
                )
                continue

            if value == "--":
                unknown_markers[field] += 1

            if field == "profileUrl":
                parsed = urlparse(value)
                if parsed.scheme not in {"http", "https"} or not parsed.netloc:
                    errors.append(f"{label}: profileUrl is not a valid HTTP(S) URL")
                if value in profile_urls:
                    errors.append(
                        f"{label}: duplicate profileUrl also used by record {profile_urls[value]}"
                    )
                else:
                    profile_urls[value] = index + 1

        canonical = json.dumps(record, sort_keys=True, separators=(",", ":"))
        if canonical in exact_records:
            errors.append(
                f"{label}: exact duplicate of record {exact_records[canonical]}"
            )
        else:
            exact_records[canonical] = index + 1

    return errors, optional_missing, unknown_markers


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "path",
        nargs="?",
        default="fighters.json",
        help="dataset JSON path (default: fighters.json)",
    )
    args = parser.parse_args()

    path = Path(args.path)
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"error: file not found: {path}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"error: invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}")
        return 1

    errors, optional_missing, unknown_markers = validate_dataset(payload)
    record_count = len(payload) if isinstance(payload, list) else 0
    print(f"records: {record_count}")
    if optional_missing:
        missing_summary = ", ".join(
            f"{field}={count}" for field, count in sorted(optional_missing.items())
        )
        print(f"optional missing fields: {missing_summary}")
    else:
        print("optional missing fields: none")
    if unknown_markers:
        unknown_summary = ", ".join(
            f"{field}={count}" for field, count in sorted(unknown_markers.items())
        )
        print(f"unknown '--' markers: {unknown_summary}")
    else:
        print("unknown '--' markers: none")

    if errors:
        print(f"validation: failed ({len(errors)} error(s))")
        for error in errors:
            print(f"- {error}")
        return 1

    print("validation: passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
