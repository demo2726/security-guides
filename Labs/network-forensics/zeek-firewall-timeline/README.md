# Zeek and Firewall Log Timeline Correlation

**Context:** IA473 · Fall 2026 · Authorized academic/training environment

I compared Zeek connection, DNS and TLS logs with firewall records to normalize timestamps, identify DNS-to-TLS relationships and distinguish observed capture activity from earlier firewall-only events.

## Recorded findings

- The displayed Zeek conn.log contained **15 connections: 11 UDP and 4 TCP**.
- Three established TLS 1.3 sessions had matching DNS answers and recorded server names.
- The final report presents **10 grouped timeline rows**, with related DNS lookups and retries grouped for clarity.
- One earlier allowed firewall session had no matching connection in the supplied Zeek output. It is not evidence that the capture covered all activity.

[Grouped UTC timeline](evidence/grouped-utc-timeline.csv) · [Time normalization example and utility](analysis/README.md)

## Time normalization

For October 29, 2026, local Eastern time in the source report was EDT (UTC-4). A recorded session start of 22:41:09 on October 29 normalized to 02:41:09 UTC on October 30. The associated firewall log time was 02:59:41 UTC. Using the log/close time instead of the start time would move the event 18 minutes and 32 seconds later.

The first firewall-only session started at 02:12:30 UTC but was logged at 02:38:49 UTC. This illustrates why both times and capture boundaries matter.

## Interpretation

Two Zeek S0 records captured attempts without a reply, while several firewall denials represented separate records of the behavior. Three TLS sessions were established; DNS answers corroborated their destination associations. A denied attempt followed by another connection did not prove they came from the same initiating process.

Registry and reverse-DNS context supported service associations. Geolocation was approximate, and anycast means a database location does not identify the actual physical server.

## Evidence limits

Source: saved *IA473 Location Awareness & Timeline Report*, Parts 1–4 and evidence limitations. The CSV follows its **ten grouped final report rows** rather than the earlier portfolio's 20-event estimate. This is not a count of raw firewall entries or a merged raw log export. Original timestamps are retained with source roles and destinations anonymized; no exact addresses or underlying logs are published. No new correlation run was performed.

## What I learned

Normalize to a consistent timeline, distinguish session start from log/close time, account for capture coverage, and obtain endpoint telemetry before assigning process or human attribution.
