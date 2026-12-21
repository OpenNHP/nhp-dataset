# Example vendor

This is a sample vendor for documentation and testing. Its data is synthetic and does not come from any real deployment.

- Sample files: [`data/example/2026/12/`](../../data/example/2026/12/)
- Machine-readable profile: [metadata.json](metadata.json)

## What it covers

- Two days of sample records, with a manifest for each day that follows [`schemas/v1.0/manifest.schema.json`](../../schemas/v1.0/manifest.schema.json).
- Source addresses use the documentation ranges from RFC 5737 and RFC 3849 (`198.51.100.0/24`, `203.0.113.0/24`, `2001:db8::/48`), so they cannot be mistaken for real hosts.

## Excluded from totals

`scripts/aggregate/count_records.py` checks these files like any other vendor's, but leaves them out of `total_records` and the per-vendor totals. The sample count appears as `example_records_excluded` in the report.

The record layout is a proposal, not a verified collector format. Treat it as an illustration only.
