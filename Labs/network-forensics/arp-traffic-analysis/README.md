# ARP Packet Capture and Behavioral Analysis

**Context:** IA473 · Fall 2026 · Authorized academic/training environment  
**Scope:** Completed short capture report; no new PCAP examination for this portfolio.

I examined a short Ethernet capture to characterize ARP requests, sender fields, broadcast traffic and rate. I used Wireshark protocol hierarchy and Ethernet endpoint statistics, exported packet fields and counted unique values in Google Sheets.

| Metric | Reported result |
| --- | ---: |
| Ethernet frames / ARP requests | 622 / 622 |
| ARP replies observed | 0 |
| Distinct Ethernet source MACs | 1 |
| Distinct ARP sender IPv4 fields | 9 |
| Distinct exported target entries | 303 |
| Capture duration | 28.969 seconds |
| Mean rate | about 21.5 packets/s |

![ARP request versus reply counts, derived from the report](evidence/arp-frame-counts.png)

[Aggregate evidence](evidence/observed-metrics.csv)

## Interpretation

All 622 frames used the Ethernet broadcast destination. The one source MAC combined with changing ARP sender fields, numerous exported target entries and a sustained request rate is consistent with generated or automated traffic. Broadcast delivery alone is normal for ARP requests.

One Ethernet source does not prove that there were nine physical sender devices. The original report notes that the 303 exported target entries may include resolved names; the numeric-only target IP count was not validated. The capture did not establish the intent of the traffic, an active attacker or the presence of responding targets.

## Integrity and evidence

The original report explicitly left SHA-1 and SHA-256 verification incomplete; the time display zone was also not independently verified. The published CSV summarizes recorded aggregates rather than claiming those integrity checks have since been completed. The average rate is 622 / 28.969, rounded.

Source: original student report, *IA473 – Assignment Three: Basic Packet Capture Analysis* (capture summary, findings 1–5 and conclusion). Original PCAP, addresses, and raw screenshots are withheld.

## What I learned

Do not infer device identity from address fields or malicious intent from unusual traffic alone. A short capture supports scoped observations, not comprehensive network attribution.
