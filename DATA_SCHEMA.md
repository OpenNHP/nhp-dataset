# Data Schema

## Scope and status

This document describes the published dashboard's logical daily summary schema. It is not a specification of the original collector log syntax. Raw log field names, delimiters, encoding, timestamp precision, and record types must be verified against actual files before documenting a physical schema.

Source: https://stats.opennhp.org/

## Daily summary

One dashboard row represents a UTC date and reporting component. The following proposed canonical names may be used for normalized exports; they are not asserted to be existing file headers.

| Dashboard label | Proposed field | Type | Meaning |
|---|---|---|---|
| Day (UTC) | `date` | ISO 8601 date | Observation day in UTC |
| Source | `source` | string | Reporting component (`nhp-server` or `nhp-ac`) |
| DROP packets (exact) | `drop_packets` | nonnegative integer | Reported dropped packet count |
| Share | `share_pct` | decimal, 0–100 | Published percentage; denominator requires collector verification |
| Unique sources | `unique_sources` | nonnegative integer | Distinct source addresses reported for this row |
| Top category | `top_category` | string | Dominant reported traffic category |
| Peak hour | `peak_hour_utc` | UTC datetime | Reported peak hourly interval; exact selection rule requires verification |
| Flags | `flags` | list of strings | Collection and provenance annotations |

### Flags

- `partial`: observation is incomplete.
- `restart`: restart-related annotation; precise detection criteria require verification.
- `history`: row originates from a saved dashboard snapshot rather than an available daily report.
- A dash on the dashboard means no displayed flag; it does not guarantee complete observation.

### Address and region information

Dashboard detail pages expose IPv4 /24 and IPv6 /48 prefixes instead of complete addresses. Region codes follow ISO 3166-1 alpha-2 as assigned by GeoIP. Prefixes are not individual addresses and geographic attribution is not attacker location. Actual repository export representation must be documented when verified.

## Missingness and aggregation

Use null for unavailable values in normalized exports, not zero. Preserve original flags. Do not sum daily distinct counts to obtain a global unique-source count. The dashboard describes a snapshot-related upper bound for its overall unique-source total and a lower bound for its region total. Historical snapshot rows are not equivalent to packet-level observations.

## File organization (proposed)

Place exports under `data/{vendor-id}/YYYY/MM/` based on UTC observation date. Retain original filenames where safe, and document source component when filenames do not identify it. The dashboard identifies `nhp_server_xdp-YYYY-MM-DD.log` as an input filename pattern; other filename patterns require verification.

## Pending physical schema verification

Before releasing logs, document actual format and sample records, record granularity, timestamp units, counter semantics, sampling or loss behavior, classification rules, GeoIP version, redaction transformations, schema version, and any source-specific differences. Do not assume the proposed summary names above occur in raw logs.
