# Data Collection Methodology

## 1. Measurement objective

Measure unsolicited network traffic observed at OpenNHP-protected infrastructure and characterize reported packet drops over time. This is observational research, not a controlled comparison against an unprotected deployment.

## 2. Observation and provenance

The public dashboard (https://stats.opennhp.org/) reports XDP filtering observations from components labeled `nhp-server` and `nhp-ac`, beginning on 2026-10-16 UTC. Its footer identifies `endpoints/xdplog-report site` as the offline report generator, daily logs retrieved by a relay cron job as inputs, and `xdplog-report history` as the generator of the historical `history.json` snapshot. The dashboard describes daily updates; repository publication cadence is not yet specified.

Conceptual flow, based on the dashboard documentation:

```text
Observed network traffic
        |
   XDP filtering
        |
   Daily collector logs
        |
   Relay / report generation
        |
   Daily reports and historical dashboard
```

Repository exports should preserve provenance and undergo disclosure review before publication. Exact collector implementation and export transformations require verification against source code and actual log samples.

## 3. Coverage and collection gaps

The measurement boundary is the instrumented host. The dashboard states that TCP port 22 scans are blocked before reaching its network interface and therefore excluded. Deployments and restarts may detach the XDP filter; resulting unavailable intervals are missing observations, not measured zeros. Historical rows may exist only as summaries because the corresponding daily logs are no longer retained by the collector.

Report coverage by component and UTC interval wherever available. Distinguish complete, partial, historical, and unavailable observations. Do not infer continuous collection from the date range alone.

## 4. Metrics and interpretation

Packet counts measure reported drops, not unique attacks or successful exploit attempts. Distinct IP counts measure observed network addresses rather than people or devices. GeoIP attribution is approximate. Traffic category labels describe observed traffic patterns; classification logic and validation are pending collector verification.

Cross-day deduplication requires underlying address information or a documented mergeable representation. The dashboard notes that older snapshot source totals can overlap with later observations, making its overall source total an upper bound. Its overall region total is a lower bound because historical region information is incomplete.

## 5. Privacy and publication controls

Repository exports publish complete source IP addresses for research accuracy; see [PRIVACY.md](PRIVACY.md) for the rationale, the limits on interpreting them, and the removal process. The dashboard masks IPv4 addresses to /24 and IPv6 addresses to /48 on its pages. Before repository publication, exports remove the observing infrastructure's own addresses, hostnames and deployment identifiers, and any credentials, tokens, private keys or payloads. Document every transformation and its analytical impact.

## 6. Reproducibility and quality assurance

Recommended release procedure (not a claim about existing automation):

1. Identify observation period, component, collector version and source file provenance.
2. Validate parsing, count semantics, timestamp boundaries and missing intervals.
3. Apply and verify disclosure controls before committing files.
4. Record file hashes, schema version, collection flags and any known omissions.
5. Publish a tagged release or immutable snapshot reference and document corrections.

Researchers should record the release or commit, time range, preprocessing, exclusions, and aggregation method in derived work.

## 7. Limitations

- Host-level observations exclude traffic blocked upstream.
- Retransmissions and repeated probes can inflate packet counts relative to distinct events.
- Source addresses may be shared, spoofed or associated with intermediary infrastructure.
- Deployment-specific observations may not generalize to the broader Internet.
- Collector sampling, event loss, counter reset behavior and classification accuracy have not yet been independently verified for this documentation.
- Packet drops alone do not demonstrate protection against every threat or quantify comparative security effectiveness.

## 8. Documentation status

This initial methodology is based on the public dashboard, not inspection of collector source code or underlying logs. Update it after validating the actual collection and export pipeline, including software versions, counter semantics, sampling, clock synchronization, retention, and privacy processing.
