# NHP Dataset — Open Cybersecurity Research Dataset

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-blue.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Total records](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FOpenNHP%2Fnhp-dataset%2Fmain%2Faggregated%2Frecord-counts.json&query=%24.total_records&label=Total%20records&color=blue)](aggregated/record-counts.json)
[![Live Statistics](https://img.shields.io/badge/Live-Statistics-green.svg)](https://stats.opennhp.org/)
[![OpenNHP](https://img.shields.io/badge/Project-OpenNHP-orange.svg)](https://github.com/OpenNHP/opennhp)

**Invisible Servers. Visible Attacks. Open Data.**

The NHP Dataset is an open cybersecurity research initiative documenting real-world unsolicited network traffic observed and dropped by OpenNHP-protected infrastructure. It supports Internet threat measurement, Zero Trust research, and reproducible security analysis.

**Dashboard:** https://stats.opennhp.org/

## Background

The Network-infrastructure Hiding Protocol (NHP) uses cryptographic authentication and authorization to control network resource visibility before access is granted. [OpenNHP](https://github.com/OpenNHP/opennhp) is its open-source implementation. This dataset focuses on observed filtering behavior, not on proving resistance to every possible attack.

## Research applications

- Internet-wide scanning and reconnaissance measurement
- Zero Trust and Software-Defined Perimeter research
- Longitudinal network traffic analysis
- Attack surface reduction and preemptive cybersecurity
- Machine learning and traffic classification
- Independent evaluation of observed filtering behavior

## Data coverage

The dashboard reports observations beginning on 2026-10-16 (UTC), with data sources labeled `nhp-server` and `nhp-ac`. Measurements come from XDP-based filtering. Historical snapshot rows may lack underlying daily logs; repository coverage may therefore differ from dashboard coverage.

A dropped packet is not necessarily a malicious attack, and a source IP address is not an attacker identity. Collection interruptions and upstream filtering constrain the observation scope.

## Responsible use

Source IP addresses are published in full for research accuracy (see [PRIVACY.md](PRIVACY.md)). The data is licensed under CC BY 4.0; in addition, we ask that you:

- treat each address as an observation of traffic, not as proof that its owner did anything wrong;
- do not use the data to harass, threaten or publicly accuse address owners;
- account for spoofing, shared addresses (CGNAT) and reassignment in your analysis;
- direct removal requests to support@opennhp.org.

## Repository organization

The intended layout is:

```text
nhp-dataset/
├── README.md
├── LICENSE
├── CITATION.cff
├── CONTRIBUTING.md
├── DATA_SCHEMA.md
├── METHODOLOGY.md
├── PRIVACY.md
│
├── schemas/
│   └── v1.0/
│       ├── packet-drop.schema.json
│       └── daily-stats.schema.json
│
├── vendors/
│   ├── opennhp/
│   │   ├── README.md
│   │   ├── metadata.json
│   │   └── signing-key.pub
│   ├── example/
│   │   ├── README.md
│   │   ├── metadata.json
│   │   └── signing-key.pub
│   ├── vendor-a/
│   │   ├── README.md
│   │   ├── metadata.json
│   │   └── signing-key.pub
│   └── vendor-b/
│       ├── README.md
│       ├── metadata.json
│       └── signing-key.pub
│
├── data/
│   ├── opennhp/
│   │   └── 2026/
│   │       ├── 10/
│   │       ├── 11/
│   │       └── 12/
│   ├── example/                  # synthetic sample data, excluded from totals
│   │   └── 2026/
│   │       └── 12/
│   │           ├── 2026-12-19.jsonl.gz
│   │           ├── 2026-12-19.manifest.json
│   │           ├── 2026-12-19.sig
│   │           ├── 2026-12-20.jsonl.gz
│   │           ├── 2026-12-20.manifest.json
│   │           └── 2026-12-20.sig
│   ├── vendor-a/
│   │   └── 2026/
│   │       └── 12/
│   └── vendor-b/
│       └── 2026/
│           └── 12/
│
├── aggregated/
│   ├── daily/
│   ├── monthly/
│   └── yearly/
│
├── scripts/
│   ├── validate/
│   ├── normalize/
│   ├── aggregate/
│   └── visualize/
│
├── research/
│   ├── papers/
│   ├── notebooks/
│   └── reports/
│
└── .github/
    ├── CODEOWNERS
    └── workflows/
        ├── validate-data.yml
        └── aggregate-data.yml
```

Directories are added as material becomes available. See [DATA_SCHEMA.md](DATA_SCHEMA.md) for field definitions and [METHODOLOGY.md](METHODOLOGY.md) for provenance, coverage, and limitations.

## Data storage convention

The standardized path is:

```text
data/{vendor-id}/{year}/{month}/
```

For example:

```text
data/opennhp/2026/12/
├── 2026-12-19.jsonl.gz
├── 2026-12-20.jsonl.gz
├── 2026-12-21.jsonl.gz
├── 2026-12-21.manifest.json
└── 2026-12-21.sig
```

The file formats and naming convention are proposed and can be adapted to the existing OpenNHP log format.

## Directory responsibilities

| Directory | Purpose |
|---|---|
| `vendors/` | Participating vendor profiles and metadata |
| `data/` | Vendor-contributed historical datasets |
| `schemas/` | Common, versioned data specifications |
| `aggregated/` | Cross-vendor statistical datasets |
| `scripts/` | Data processing and analysis tools |
| `research/` | Research papers, reports and experiments |
| `.github/` | Contribution governance and automated validation |

## Design principles

- **Vendor neutrality:** Support both open-source and commercial NHP implementations.
- **Vendor-level aggregation:** Each vendor aggregates data from its own deployments before submission.
- **Privacy by design:** No deployment identifiers or sensitive infrastructure information are required.
- **Common data schema:** Enable consistent cross-vendor statistical analysis.
- **Cryptographic integrity:** Optionally authenticate contributed datasets through digital signatures.
- **Open research:** All published datasets are licensed under CC BY 4.0.

## Vendor registration and verification

### Registration

A vendor contributes under one folder, named by its vendor ID. The ID is lowercase letters, digits and hyphens, and must match the vendor's folder under `data/`, its `vendors/` profile and the `vendor_id` in every manifest.

A vendor is registered by the following files in `vendors/<vendor-id>/`:

- `README.md` and `metadata.json`: the vendor's profile.
- `signing-key.pub`: the vendor's public key, PEM-encoded Ed25519. Required for any manifest that declares a signature.

The counting script refuses data from any vendor that is not registered. A vendor whose `README.md` or `metadata.json` is missing, or whose `metadata.json` `vendor_id` does not match its folder, has every file reported as an error and left out of the totals. A signed manifest also needs `signing-key.pub`.

### Validation

[`scripts/aggregate/count_records.py`](scripts/aggregate/count_records.py) checks each daily file in this order:

1. The vendor is registered (see Registration above).
2. The file is named `YYYY-MM-DD.jsonl.gz` and sits in the matching `data/<vendor-id>/YYYY/MM/` folder.
3. A `YYYY-MM-DD.manifest.json` exists beside it. A missing manifest is an error.
4. The manifest validates against [`schemas/v1.0/manifest.schema.json`](schemas/v1.0/manifest.schema.json).
5. The manifest describes the file: the vendor ID, date, file name, size, SHA-256 and record count all match.
6. If the manifest declares a signature, the signature verifies (see below).

Only files that pass every check are counted. Any failure is listed in `aggregated/record-counts.json`, and the run exits with an error.

### Signature verification

A manifest may declare a signature. Its `signature` object names a detached signature file and a key ID:

```json
"signature": {
  "file": "2026-12-21.sig",
  "algorithm": "ed25519",
  "key_id": "<SHA-256 hex of the raw public key>"
}
```

The check works as follows:

- The signature file must be named `YYYY-MM-DD.sig` for the manifest's date.
- The signature is a detached Ed25519 signature over the exact bytes of the manifest file. Signing the manifest covers the data file's hash, size and record count, so one signature covers the whole day.
- The `key_id` must equal the SHA-256 of the raw 32-byte public key in `vendors/<vendor-id>/signing-key.pub`.
- The signature must verify against that key.

Unsigned manifests (`"signature": null`) are accepted without verification. Their counts are not authenticated.

A signature verifies provenance and integrity: the vendor's registered key signed this manifest, and it has not changed since. It does not show that the vendor's observations are accurate.

## Getting started

Clone the repository and select a dataset release or commit and observation period. Inspect the available files and their schema before analysis. Retain collection flags and distinguish missing values from measured zeros. Do not assume that historical dashboard summaries have corresponding raw logs.

## Privacy and responsible disclosure

Public dashboard detail pages mask IPv4 addresses to /24 and IPv6 addresses to /48. Repository exports should be reviewed for sensitive information before publication; dashboard masking does not establish that source logs are sanitized. Network prefixes may still be identifying in some contexts.

## Citation

Please cite the specific release or commit used in your research. See [CITATION.cff](CITATION.cff).

OpenNHP Project. *NHP Dataset: An Open Cybersecurity Research Dataset*. https://github.com/OpenNHP/nhp-dataset

## License

Published datasets and dataset documentation are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/), to the extent OpenNHP holds the relevant rights. Provide attribution, link to the license, and indicate changes as required. The license does not override privacy or third-party rights. See `LICENSE` for the full terms. Software, if added, may carry a separately identified license.

## Contributions

Research findings, analysis scripts, documentation improvements, and data quality reports are welcome through GitHub issues and pull requests. Do not submit sensitive or unsanitized logs in public issues.

## Resources

- [OpenNHP website](https://opennhp.org/)
- [OpenNHP source code](https://github.com/OpenNHP/opennhp)
- [Network statistics dashboard](https://stats.opennhp.org/)
- [NIST SP 800-207: Zero Trust Architecture](https://doi.org/10.6028/NIST.SP.800-207)

---

**OpenNHP — Making the Internet Trustworthy.**

Open Source · Open Data · Open Research
