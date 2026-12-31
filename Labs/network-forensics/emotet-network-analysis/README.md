# Emotet Network Traffic Investigation

**Context:** IA473 · Fall 2026 · Authorized analysis of a published historical malware-traffic training capture (March 7, 2023)

I examined historical Emotet epoch 4 spambot traffic using Wireshark, capture metadata, HTTP object listings, endpoint statistics and the dataset's published indicator summary. Analysis was network-focused and did not involve executing the malware.

| Recorded result | Value |
| --- | ---: |
| Packets | 75,547 |
| Capture duration | 930.034203 seconds (15 min 30 s) |
| Capture size | 61,836,887 bytes |
| Publisher-listed C2 addresses observed at the time of analysis | 16 of 16 |
| IPv4 addresses in mail-filtered view | 93 |
| External destinations in that view | 92 |

[Aggregate evidence](evidence/observed-metrics.csv) · [Evidence and interpretation matrix](documentation/evidence-matrix.md)

## Investigation

- Recorded PCAP metadata and compared the reported SHA-256 command output with the Wireshark file-properties display; the recorded values matched.
- Examined an observed HTTP request and HTTP object listing at the reported frame references.
- Compared connection destinations against the historical dataset's published C2 indicators.
- Counted external mail endpoints by excluding the workstation from the filtered address view.
- Considered endpoint evidence necessary to verify execution, authentication and impact.

The pattern is consistent with the known training dataset's download, command-and-control and spambot behavior. The affected workstation is represented by a role label. Neither the hostname nor the user account was identified by the reviewed network evidence.

## Recommendations

Isolate the suspected workstation if this were an authorized live response, preserve original evidence, investigate process and authentication records, and review whether workstation mail delivery should be restricted to approved relays. Indicator matches are starting points for investigation, not proof that every remote address is malicious.

## Evidence limits

Source: saved *IA473 Emotet Network Forensics Report* (capture metadata, findings, and conclusion). The capture digest was recorded and compared historically; it was not rehashed for this portfolio. The 92 destinations represent a filtered unique-address count, not a count of accepted or delivered emails.

Original packets, malware binaries, payloads, operational addresses, URLs and raw IOCs are not included. Historical reputation lookups are not current reputation findings and are not reproduced. No claim is made about specific credential theft, malware execution or successful email delivery.
