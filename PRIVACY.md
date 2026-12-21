# Privacy and Responsible Disclosure

This dataset documents unsolicited network traffic. Source addresses are not attacker identities, and a dropped packet is not necessarily malicious.

## What the public dashboard does

- Detail pages mask IPv4 addresses to /24 and IPv6 addresses to /48.
- Region codes are ISO 3166-1 alpha-2 values assigned by GeoIP. They are approximate and do not indicate attacker location.

## What repository exports must do

Dashboard masking does not establish that source logs are sanitized. Before any file is committed, review it for:

- full IP addresses, or prefixes that are identifying in context;
- credentials, tokens, private keys and payloads;
- confidential infrastructure details, such as hostnames, deployment identifiers or internal topology.

Remove or transform sensitive fields, and document each transformation and its analytical impact in the accompanying manifest or METHODOLOGY.md. Prefix truncation is not a guarantee of anonymity.

## Vendor contributions

Vendors aggregate their own deployments before submission. No deployment identifiers or sensitive infrastructure information are required.

## Reporting a privacy or security concern

Do not post sensitive data in public issues. Report a concern about content in this repository by opening an issue that describes the problem without including the sensitive material itself, or by contacting the maintainers privately if the issue exposes sensitive data.
