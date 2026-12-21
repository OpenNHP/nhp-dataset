#!/usr/bin/env python3
"""Count dataset records and verify them against each day's manifest.

Run from the repository root:

    python3 scripts/aggregate/count_records.py
    python3 scripts/aggregate/count_records.py --root data --out aggregated/record-counts.json

The script walks data/<vendor-id>/<year>/<month>/YYYY-MM-DD.jsonl.gz. A record is a
non-blank line of the decompressed file. Vendors listed in EXAMPLE_VENDORS (currently
"example") are verified like any other but left out of the totals. For each file it checks the sibling
YYYY-MM-DD.manifest.json against schemas/v1.0/manifest.schema.json: the file name,
size, SHA-256 and record count must all agree.

Output: a JSON report (default aggregated/record-counts.json) with totals per vendor
and month, and every issue found. Files that cannot be read are excluded from the
totals and reported as errors.

Exit status: 0 if there are no errors, 1 if any error was found, 2 if the data root
does not exist. Warnings (for example a day without a manifest) do not change it.

Standard library only; Python 3.8 or later.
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

MANIFEST_VERSION = "1.0"
DAY_FILE_RE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})\.jsonl\.gz$")
VENDOR_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
MANIFEST_SUFFIX = ".manifest.json"
DATA_SUFFIX = ".jsonl.gz"
REQUIRED_KEYS = (
    "manifest_version",
    "vendor_id",
    "date",
    "schema_version",
    "components",
    "coverage",
    "flags",
    "record_unit",
    "record_count",
    "files",
    "collector_version",
    "redactions",
    "signature",
    "generated_at_utc",
)
ALLOWED_COMPONENTS = {"nhp-server", "nhp-ac"}
ALLOWED_COVERAGE = {"complete", "partial"}
ALLOWED_FLAGS = {"partial", "restart", "history"}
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
    if not isinstance(data, dict):
        return ["manifest is not a JSON object"]

    problems = [f"missing key '{key}'" for key in REQUIRED_KEYS if key not in data]
    problems += [f"unknown key '{key}'" for key in data if key not in REQUIRED_KEYS]

    if data.get("manifest_version") != MANIFEST_VERSION:
        problems.append(f"manifest_version must be '{MANIFEST_VERSION}'")
    if data.get("vendor_id") != vendor:
        problems.append(f"vendor_id '{data.get('vendor_id')}' does not match folder '{vendor}'")
    if data.get("date") != day:
        problems.append(f"date '{data.get('date')}' does not match file name date '{day}'")

    components = data.get("components")
    if (
        not isinstance(components, list)
        or not components
        or not set(components) <= ALLOWED_COMPONENTS
    ):
        problems.append("components must be a non-empty list drawn from nhp-server, nhp-ac")
    if data.get("coverage") not in ALLOWED_COVERAGE:
        problems.append("coverage must be 'complete' or 'partial'")
    flags = data.get("flags")
    if not isinstance(flags, list) or not set(flags) <= ALLOWED_FLAGS:
        problems.append("flags must be a list drawn from partial, restart, history")

    files = data.get("files")
    if not isinstance(files, list) or len(files) != 1 or not isinstance(files[0], dict):
        problems.append("files must contain exactly one object")
        return problems
    entry = files[0]
    if entry.get("name") != data_file.name:
        problems.append(f"files[0].name '{entry.get('name')}' does not match '{data_file.name}'")
    if entry.get("sha256") != sha:
        problems.append("files[0].sha256 does not match the file")
    if entry.get("bytes") != size:
        problems.append(f"files[0].bytes {entry.get('bytes')} does not match file size {size}")
    if entry.get("records") != records:
        problems.append(f"files[0].records {entry.get('records')} does not match counted {records}")
    if data.get("record_count") != records:
        problems.append(f"record_count {data.get('record_count')} does not match counted {records}")

    signature = data.get("signature")
    if signature is not None:
        if not isinstance(signature, dict) or "file" not in signature:
            problems.append("signature must be null or an object with a 'file' key")
        elif not (manifest_path.parent / str(signature["file"])).is_file():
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
        if vendor in EXAMPLE_VENDORS:
            example_records += records
        else:
            days_counted += 1
            months[vendor][f"{year}-{month}"] += records

        manifest_path = data_file.with_name(day + MANIFEST_SUFFIX)
        if not manifest_path.is_file():
            add("warning", data_file, "no manifest; count not verified")
            continue
        for problem in check_manifest(manifest_path, data_file, vendor, day, sha, size, records):
            add("error", manifest_path, problem)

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
