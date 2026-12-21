#!/usr/bin/env python3
"""Count dataset records and verify them against each day's manifest.

Run from the repository root:

    python3 scripts/aggregate/count_records.py
    python3 scripts/aggregate/count_records.py --root data --out aggregated/record-counts.json

Requires jsonschema and rfc3339-validator:

    pip install jsonschema rfc3339-validator

The script walks data/<vendor-id>/<year>/<month>/YYYY-MM-DD.jsonl.gz. A record is a
non-blank line of the decompressed file. Each YYYY-MM-DD.manifest.json is validated
against schemas/v1.0/manifest.schema.json, which is the only definition of the
manifest's fields and types. The script then checks what a schema cannot: that the
manifest describes this file (vendor folder, date, name, size, SHA-256 and record
count) and that a declared signature file exists.

Vendors listed in EXAMPLE_VENDORS (currently "example") are verified like any other
but left out of the totals.

Output: a JSON report (default aggregated/record-counts.json) with totals per vendor
and month, and every issue found. A file is counted only if it can be read and its
manifest validates; any other file is reported as an error and excluded from the totals.

Exit status: 0 if there are no errors, 1 if any error was found, 2 if the data root,
the schema or a dependency is missing. Warnings (for example blank lines) do not
change the exit status.

Python 3.8 or later.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:  # reported in main() with the install command
    Draft202012Validator = FormatChecker = None

SCHEMA_PATH = Path(__file__).resolve().parents[2] / "schemas" / "v1.0" / "manifest.schema.json"
DAY_FILE_RE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})\.jsonl\.gz$")
VENDOR_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
MANIFEST_SUFFIX = ".manifest.json"
DATA_SUFFIX = ".jsonl.gz"
# Sample data for documentation and testing. Still verified, but kept out of the totals.
EXAMPLE_VENDORS = {"example"}


def scan_gzip(path: Path) -> tuple[int, int]:
    """Return (non-blank lines, blank lines) in the decompressed file."""
    records = blank = 0
    with gzip.open(path, "rb") as fh:
        for line in fh:
            if line.strip():
                records += 1
            else:
                blank += 1
    return records, blank


def sha256_and_size(path: Path) -> tuple[str, int]:
    """Return (SHA-256 hex digest, size in bytes) of the file as stored."""
    digest = hashlib.sha256()
    size = 0
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
            size += len(chunk)
    return digest.hexdigest(), size


def check_manifest(
    validator,
    manifest_path: Path,
    data_file: Path,
    vendor: str,
    day: str,
    sha: str,
    size: int,
    records: int,
) -> list[str]:
    """Return the problems found; an empty list means the manifest agrees with the file."""
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return [f"unreadable manifest: {exc}"]

    schema_problems = [
        f"{'/'.join(str(part) for part in error.path) or '<root>'}: {error.message}"
        for error in sorted(validator.iter_errors(data), key=lambda e: list(e.path))
    ]
    if schema_problems:
        return schema_problems

    # The schema has checked the structure, so these lookups are safe.
    problems = []
    if data["vendor_id"] != vendor:
        problems.append(f"vendor_id '{data['vendor_id']}' does not match folder '{vendor}'")
    if data["date"] != day:
        problems.append(f"date '{data['date']}' does not match file name date '{day}'")

    entry = data["files"][0]
    if entry["name"] != data_file.name:
        problems.append(f"files[0].name '{entry['name']}' does not match '{data_file.name}'")
    if entry["sha256"] != sha:
        problems.append("files[0].sha256 does not match the file")
    if entry["bytes"] != size:
        problems.append(f"files[0].bytes {entry['bytes']} does not match file size {size}")
    if entry["records"] != records:
        problems.append(f"files[0].records {entry['records']} does not match counted {records}")
    if data["record_count"] != records:
        problems.append(f"record_count {data['record_count']} does not match counted {records}")

    signature = data["signature"]
    if signature is not None and not (manifest_path.parent / signature["file"]).is_file():
        problems.append(f"signature file '{signature['file']}' not found")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Count dataset records and verify manifests.")
    parser.add_argument("--root", type=Path, default=Path("data"), help="data directory (default: data)")
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("aggregated/record-counts.json"),
        help="report path (default: aggregated/record-counts.json)",
    )
    args = parser.parse_args(argv)

    if Draft202012Validator is None:
        print("error: missing dependency; run: pip install jsonschema rfc3339-validator", file=sys.stderr)
        return 2
    if "date-time" not in FormatChecker().checkers:
        # Without rfc3339-validator, generated_at_utc would pass unchecked.
        print("error: missing dependency; run: pip install rfc3339-validator", file=sys.stderr)
        return 2
    if not SCHEMA_PATH.is_file():
        print(f"error: schema not found: {SCHEMA_PATH}", file=sys.stderr)
        return 2
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema, format_checker=FormatChecker())

    root: Path = args.root
    if not root.is_dir():
        print(f"error: data root not found: {root}", file=sys.stderr)
        return 2

    issues: list[dict[str, str]] = []

    def add(severity: str, path: Path, problem: str) -> None:
        issues.append({"severity": severity, "path": path.as_posix(), "problem": problem})

    months: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    days_counted = 0
    example_records = 0

    for data_file in sorted(root.glob(f"*/*/*/*{DATA_SUFFIX}")):
        vendor, year, month = data_file.relative_to(root).parts[:3]
        match = DAY_FILE_RE.match(data_file.name)
        if not match or match.group(1) != year or match.group(2) != month:
            add("error", data_file, "name must be YYYY-MM-DD.jsonl.gz inside the matching year/month folders")
            continue
        if not VENDOR_RE.match(vendor):
            add("error", data_file, f"invalid vendor folder name '{vendor}'")
            continue

        day = data_file.name[: -len(DATA_SUFFIX)]
        try:
            records, blank = scan_gzip(data_file)
            sha, size = sha256_and_size(data_file)
        except (OSError, EOFError) as exc:
            add("error", data_file, f"cannot read file: {exc}")
            continue

        if blank:
            add("warning", data_file, f"{blank} blank line(s) not counted")

        manifest_path = data_file.with_name(day + MANIFEST_SUFFIX)
        if not manifest_path.is_file():
            add("error", data_file, "required manifest is missing")
            continue
        problems = check_manifest(validator, manifest_path, data_file, vendor, day, sha, size, records)
        if problems:
            for problem in problems:
                add("error", manifest_path, problem)
            continue

        # Only files whose manifest validates reach the totals.
        if vendor in EXAMPLE_VENDORS:
            example_records += records
        else:
            days_counted += 1
            months[vendor][f"{year}-{month}"] += records

    for manifest_path in sorted(root.glob(f"*/*/*/*{MANIFEST_SUFFIX}")):
        day = manifest_path.name[: -len(MANIFEST_SUFFIX)]
        if not manifest_path.with_name(day + DATA_SUFFIX).is_file():
            add("error", manifest_path, "manifest has no matching data file")

    vendors = {}
    total = 0
    for vendor in sorted(months):
        month_totals = dict(sorted(months[vendor].items()))
        vendor_total = sum(month_totals.values())
        vendors[vendor] = {"records": vendor_total, "months": month_totals}
        total += vendor_total

    errors = sum(1 for issue in issues if issue["severity"] == "error")
    report = {
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "record_unit": "log_line",
        "days_counted": days_counted,
        "total_records": total,
        "vendors": vendors,
        "example_records_excluded": example_records,
        "error_count": errors,
        "warning_count": len(issues) - errors,
        "issues": issues,
    }

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    print(
        f"days counted: {days_counted}; total records: {total}; "
        f"errors: {errors}; warnings: {len(issues) - errors}"
    )
    print(f"wrote {args.out}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
