# NHP Dataset — Open Cybersecurity Research Dataset

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-blue.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Live Statistics](https://img.shields.io/badge/Live-Statistics-green.svg)](https://stats.opennhp.org/)
[![OpenNHP](https://img.shields.io/badge/Project-OpenNHP-orange.svg)](https://github.com/OpenNHP/opennhp)

**Invisible Servers. Visible Attacks. Open Data.**

The **NHP Dataset** is an open cybersecurity research dataset of real-world network scans, probes, and unauthorized network traffic observed and blocked by infrastructure protected by the Network-infrastructure Hiding Protocol (NHP).

This repository aims to provide researchers, security practitioners, and AI developers with empirical data for studying Internet threats, evaluating Zero Trust architectures, and advancing proactive cybersecurity technologies.

**Live Statistics Dashboard:** https://stats.opennhp.org/

---

## 1. Background

The openness of traditional TCP/IP networks enables unauthorized entities to discover, fingerprint, and potentially exploit publicly exposed network services.

With the rapid advancement of artificial intelligence, autonomous vulnerability discovery and exploitation are becoming increasingly scalable, creating new challenges for conventional cybersecurity approaches.

The **Network-infrastructure Hiding Protocol (NHP)** introduces a cryptography-driven, Zero Trust approach that conceals protected network resources from unauthorized entities and establishes trust before granting network access.

Rather than exposing services and attempting to detect attacks afterward, NHP reduces the attack surface by making protected services inaccessible to unauthorized entities by default.

[OpenNHP](https://github.com/OpenNHP/opennhp) is the open-source implementation of NHP.

## 2. Research Objectives

This dataset is intended to support:

- **Internet Threat Measurement:** Understand the scale, frequency, distribution, and evolution of unsolicited Internet traffic.
- **Network Reconnaissance Analysis:** Study port scanning, service discovery, and automated probing activities.
- **Zero Trust Research:** Evaluate network hiding and authentication-before-access mechanisms.
- **Attack Surface Reduction:** Investigate the effectiveness of proactive network security architectures.
- **AI-Powered Cybersecurity:** Support machine learning, anomaly detection, and automated threat analysis.
- **Threat Intelligence:** Identify temporal patterns, traffic characteristics, and emerging threat trends.
- **Independent Validation:** Enable reproducible and transparent security research using real-world observations.

## 3. Data Collection

The dataset originates from operational OpenNHP-protected infrastructure receiving real-world Internet traffic.

Unauthorized network packets are monitored and silently dropped through an eXpress Data Path (XDP)-based filtering mechanism before reaching protected application services.

The public statistics dashboard reports observations from OpenNHP components, including:

- **NHP-Server:** The NHP control plane component.
- **NHP-AC:** The NHP access control component responsible for enforcing network visibility and access policies.

Data collection began on **October 16, 2026**, as reported by the public dashboard.

The dashboard is designed to provide daily updates, with timestamps and daily aggregation based on Coordinated Universal Time (UTC).

## 4. Dataset Overview

The public statistics include the following categories of information:

| Category | Description |
|---|---|
| Observation Date | Date of network traffic observation in UTC |
| Data Source | OpenNHP component associated with the observation |
| Dropped Packets | Number of network packets dropped by the filtering mechanism |
| Unique Sources | Number of distinct observed source IP addresses |
| Geographic Distribution | Geographic attribution derived from source IP addresses |
| Traffic Classification | Classification of observed network traffic |
| Temporal Distribution | Distribution of observed traffic over time |
| Collection Status | Partial observations, restarts, and other collection conditions |

The availability and granularity of individual fields may vary between dataset versions.

## 5. Live Statistics

The live statistics dashboard provides an interactive view of observed network activity, including historical trends, traffic classifications, geographic distributions, and daily summaries.

**Dashboard:** https://stats.opennhp.org/

The dashboard provides an accessible visualization of the observed data, while this repository is intended to preserve historical datasets for independent analysis and research.

## 6. Privacy and Responsible Data Disclosure

This project is committed to responsible data collection and disclosure.

The public dashboard applies source IP address truncation:

- IPv4 addresses are truncated to the /24 prefix.
- IPv6 addresses are truncated to the /48 prefix.

Dataset releases should exclude credentials, private cryptographic keys, personally identifiable information, application payloads containing sensitive information, and confidential infrastructure details.

IP address truncation reduces identification risks but does not necessarily guarantee complete anonymization.

Researchers are encouraged to use the dataset responsibly and in accordance with applicable privacy laws and research ethics.

## 7. Research Considerations and Limitations

Researchers should consider the following limitations when interpreting the dataset:

- An unauthorized packet does not necessarily represent a malicious attack.
- Multiple packets may originate from the same scanning activity or connection attempt.
- Source IP addresses do not necessarily identify individual attackers.
- Geographic attribution based on IP addresses may be affected by VPNs, proxies, NAT, and compromised infrastructure.
- Traffic blocked by upstream network controls is not represented in host-level observations.
- Collection interruptions caused by system restarts or deployments must be treated as missing observations rather than zero traffic.
- Observations from specific OpenNHP deployments may not represent the entire Internet threat landscape.
- Packet-drop statistics alone do not establish the effectiveness of NHP against every category of cyberattack.

The dataset provides empirical evidence of observed network activity and filtering behavior, rather than definitive attribution of malicious actors or their intentions.

## 8. Potential Research Applications

The dataset may be used in research areas including:

- Zero Trust Network Architecture (ZTNA)
- Software-Defined Perimeter (SDP)
- Network-infrastructure Hiding Protocol (NHP)
- Internet-wide scanning and reconnaissance
- Preemptive cybersecurity
- Attack surface management
- Network traffic classification
- Distributed Denial-of-Service (DDoS) research
- AI-driven threat detection
- Cyber threat intelligence
- Network security benchmarking
- Longitudinal Internet threat measurement

## 9. Reproducibility

To support reproducible research, researchers are encouraged to document:

- The dataset release or Git commit identifier.
- The observation time range.
- Data preprocessing and filtering methods.
- Traffic classification criteria.
- Statistical analysis methodologies.
- Treatment of incomplete observations and collection gaps.

Researchers are welcome to share analysis scripts, experimental results, visualizations, and academic publications derived from this dataset.

## 10. Citation

If you use this dataset in academic research, publications, presentations, or derivative datasets, please provide appropriate attribution to the OpenNHP Project.

### Suggested Citation

OpenNHP Project. *NHP Dataset: An Open Cybersecurity Research Dataset for Zero Trust Network Security*. 2026–present.

https://github.com/OpenNHP/nhp-dataset

### BibTeX

```bibtex
@misc{opennhp_dataset,
  author       = {{OpenNHP Project}},
  title        = {{NHP Dataset: An Open Cybersecurity
                   Research Dataset for Zero Trust
                   Network Security}},
  year         = {2026},
  howpublished = {GitHub Repository},
  url          = {https://github.com/OpenNHP/nhp-dataset},
  note         = {Continuously maintained research dataset}
}
```

## 11. License

The datasets and log files in this repository are licensed under the **[Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)**.

Subject to the applicable license terms, users are free to:

- **Share:** Copy and redistribute the dataset.
- **Adapt:** Transform, analyze, and build upon the dataset.
- **Use commercially:** Incorporate the dataset into academic or commercial applications.

Appropriate attribution must be provided, a link to the license must be included, and modifications must be indicated where required by the license.

The dataset is provided without warranties of accuracy, completeness, or fitness for any particular purpose.

## 12. Contributions

The OpenNHP community welcomes contributions from academic researchers, cybersecurity professionals, and open-source developers.

Contributions may include:

- Data analysis and visualization tools
- Research papers and experimental results
- Dataset quality improvements
- Traffic classification methodologies
- Privacy-preserving data processing techniques
- Documentation and reproducibility improvements

Please use GitHub Issues and Pull Requests to participate.

## 13. Related Resources

| Resource | Link |
|---|---|
| OpenNHP Official Website | https://opennhp.org/ |
| OpenNHP Source Code | https://github.com/OpenNHP/opennhp |
| NHP Research Dataset | https://github.com/OpenNHP/nhp-dataset |
| Live Network Statistics | https://stats.opennhp.org/ |
| NIST Zero Trust Architecture (SP 800-207) | https://doi.org/10.6028/NIST.SP.800-207 |
| CSA Software-Defined Perimeter Specification v2.0 | https://cloudsecurityalliance.org/artifacts/software-defined-perimeter-zero-trust-specification-v2 |

---

**OpenNHP — Making the Internet Trustworthy.**

Open Source · Open Data · Open Research
