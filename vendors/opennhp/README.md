# OpenNHP

OpenNHP is the open-source implementation of the Network-infrastructure Hiding Protocol (NHP). This vendor profile describes the OpenNHP-protected infrastructure whose filtered traffic is published in this dataset.

- **Project:** [github.com/OpenNHP/opennhp](https://github.com/OpenNHP/opennhp)
- **Website:** [opennhp.org](https://opennhp.org/)
- **Live statistics:** [stats.opennhp.org](https://stats.opennhp.org/)

## Components

- **NHP-Server:** the NHP control plane component.
- **NHP-AC:** the access control component that enforces network visibility and access policies.

## Data

- Observations begin on **2026-10-16 (UTC)**.
- Data is collected from XDP-based filtering and stored under [`data/opennhp/`](../../data/opennhp/).
- Historical dashboard snapshot rows may not have corresponding raw logs. See [METHODOLOGY.md](../../METHODOLOGY.md) for coverage gaps and limitations.

The machine-readable profile is in [metadata.json](metadata.json).
