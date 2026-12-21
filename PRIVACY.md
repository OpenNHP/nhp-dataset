# Privacy and Responsible Disclosure

This dataset documents unsolicited network traffic. A source address is not an attacker identity, and a dropped packet is not necessarily malicious.

## Source IP addresses are published in full

Repository exports keep **complete source IPv4 and IPv6 addresses**. Research on scanning behavior depends on them: following one source across days, correlating with other datasets and blocklists, attributing traffic to networks and ASNs, and studying spoofing. Masking would make those results inaccurate.

The public dashboard (https://stats.opennhp.org/) still masks addresses on its pages (IPv4 to /24, IPv6 to /48). The repository is the research copy.

Read every address with these limits in mind:

- **It may not belong to the actor behind the traffic.** Much scanning comes from compromised hosts, whose owners are victims.
- **It may be shared or reassigned.** Carrier-grade NAT puts many users behind one address, and addresses change hands over time.
- **It may be spoofed.** UDP source addresses can be forged.
- **A listing is an observation, not an accusation.** It records that a packet with this source address reached the filter and was dropped. It does not establish intent, maliciousness or responsibility.

## What exports still remove

Before any file is committed, exports remove or replace:

- the observing infrastructure's own addresses, hostnames, deployment identifiers and internal topology;
- credentials, tokens, private keys and packet payloads, should any ever appear.

Each transformation, and its analytical impact, is documented in [METHODOLOGY.md](METHODOLOGY.md) or the accompanying manifest.

## Removal requests

If you control an IP address in this dataset and want it removed, email **support@opennhp.org** with the address and evidence that you control it (for example, a request from a contact listed for it in WHOIS/RDAP). We will remove it from future exports and from the current files.

Git history is permanent and public: earlier commits, and copies others have made, cannot be recalled. We will say so in our reply.

## Reporting a privacy or security concern

Do not post sensitive data in public issues. Describe the problem without the sensitive material itself, or contact the maintainers privately at support@opennhp.org.

## Vendor contributions

Vendors aggregate their own deployments before submission and decide whether to publish source addresses in full. No deployment identifiers or sensitive infrastructure information are required.
