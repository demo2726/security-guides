# Firewall Log Triage and IDS/IPS Analysis

**Context:** IA473 · Fall 2026 · Authorized academic/training environment  
**Scope:** Completed log-triage and detection design as part of capstone preparation

Profiled firewall events, reconciled firewall and packet clocks, investigated traffic patterns and developed behavior-based IDS/IPS detection ideas for the controlled case dataset.

## Tools and skills

Wireshark, Firewall log analysis, Google Sheets, Network indicators, IDS/IPS rule design, Time correlation

## Log profile

| Event measure | Count |
| --- | ---: |
| Total event records | 813 |
| LAN-OUT allow | 558 |
| LAN-OUT drop | 241 |
| WAN-IN drop | 14 |
| Distinct internal source addresses | 7 |

Compared source/destination/port frequencies, sent and received byte values and packet timing. The anchor event supported clock agreement at that point, not proof of no drift throughout the capture.

## Detection and triage approach

Explored behavior-based detection ideas for unusual inbound legacy services, repeated outbound connections, rapid SYN activity, unusual HTTP client strings, large outbound HTTP transfers and legacy SMB negotiation. Distinguished an indicator of compromise (IOC) from an indicator of attack/behavior (IOA) and documented interpretation limits.

The [network incident capstone](../network-incident-capstone/) applies this work to a full case analysis.

## Evidence to accompany this write-up

- Sanitized firewall summary/pivot table.
- Firewall-versus-PCAP anchor comparison.
- Illustrative detection logic and matching packet view, with course material removed.

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

Detection ideas are not production-tested rules. Firewall allow is not proof of successful application authentication; IP/port indicators may have legitimate explanations.

## What I learned

Correlate logs with the underlying packet evidence; favor behavioral detections with clear tuning and false-positive limits.

