# Splunk — Centralized Windows, Linux and Firewall Logging

**Context:** IA462 · Fall 2026 · Authorized academic/training environment  
**Scope:** Implemented and verified log collection; not a production SIEM deployment

Deployed Splunk Enterprise on Ubuntu to aggregate logs from three platforms, troubleshoot missing events, and confirm fresh data could be searched centrally.

## Tools and skills

Splunk Enterprise 9.3.1, Universal Forwarder, Syslog, Windows Event Logs, Linux authentication logs, pfSense filterlog, NTP

## Data flow

```mermaid
flowchart LR
 W[Windows DC / event logs] -->|Universal Forwarder| S[Splunk Enterprise]
 L[Ubuntu utility / auth and syslog] -->|Universal Forwarder| S
 F[pfSense / firewall syslog] --> S
 S --> Q[Search and event validation]
```

| Metric | Documented result |
| --- | ---: |
| Reporting source systems | 3 |
| Host/source/sourcetype combinations | 10 |
| Historical events in inventory | 243,096 |

Windows data included Security, System, Application, Setup, Directory Service, DNS Server and DFS Replication. Linux provided authentication and system logs; the firewall provided filterlog messages.

## Validation and troubleshooting

Configured forwarding and a syslog receiver, verified service startup, and checked sources individually. When recent Windows searches did not show expected records, I investigated timestamps and corrected the domain controller time policy. Fresh test activity then appeared in searches from all three systems.

Example inventory query (illustrative, sanitized):
```spl
index=*
| stats count by host source sourcetype
| sort - count
```
A separate recent-time search should be used to distinguish historical ingestion from currently working delivery.

## Evidence to accompany this write-up

- Multi-source Splunk event inventory (redact host identifiers).
- Recent search with fresh test events from all three sources.
- Windows Security log and pfSense filterlog samples with data minimized.
- Time-source correction and offset verification.

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

The report documents Splunk Enterprise, not the separately licensed Enterprise Security app. Automated detections, SOAR, encrypted transports, retention sizing and production scalability were not verified.

## What I learned

A search returning historical data does not prove current forwarding is healthy. Validate end-to-end delivery with known test events and synchronized clocks.

