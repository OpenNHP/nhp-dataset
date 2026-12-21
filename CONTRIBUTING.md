# Contributing to the NHP Dataset

Research findings, analysis scripts, documentation improvements and data quality reports are welcome through GitHub issues and pull requests.

## Before you contribute

- **Do not submit sensitive or unsanitized logs** in issues, pull requests or commits. Full source IP addresses are allowed; your own infrastructure details, credentials and payloads are not. Follow [PRIVACY.md](PRIVACY.md).
- Read [METHODOLOGY.md](METHODOLOGY.md) and [DATA_SCHEMA.md](DATA_SCHEMA.md) so that your changes respect the documented count semantics, coverage gaps and limitations.
- Keep dashboard figures, collector output and your own interpretation clearly separated.

## Data contributions

- Place vendor-contributed data under `data/{vendor-id}/{year}/{month}/`, as described in the README.
- Include a manifest and, where available, a signature for each published file.
- Use `null` for unavailable values, not zero, and preserve collection flags.
- Each vendor aggregates its own deployments before submission; no deployment identifiers are required.

## Commits and pull requests

- Sign your commits with a verified GPG or SSH key.
- Describe what changed and which data, schema version or time range it affects.
- Keep changes to published datasets reviewable: one vendor or one month per pull request where practical.

## Licensing

By contributing, you agree that published datasets and documentation are licensed under [CC BY 4.0](LICENSE), and that your contribution does not include third-party material you lack the rights to share.
