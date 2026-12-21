# Network Incident Investigation — PCAP and Firewall Correlation

**Context:** IA473 · Fall 2026 · Authorized academic/training environment  
**Scope:** Completed capstone investigation and executive presentation

Investigated an authorized simulated business-network incident using a packet capture, firewall records, DHCP leases and directory data. Developed a timeline, identified affected hosts and communicated containment recommendations and evidence limitations.

## Tools and skills

Wireshark 4.6.4, Firewall logs, DHCP correlation, SHA-256, HTTP, SMB, RDP, DNS, MITRE ATT&CK mapping, Incident reporting

## Scope and integrity

The four source files matched the supplied SHA-256 reference values at intake and final verification. The capture contained 13,580 packets. I correlated timestamp standards, inventory and network events using Wireshark and command-line log filtering. TShark was installed, but file-access problems prevented relying on its output.

## Sanitized incident timeline

| Relative stage | Observation | Interpretation |
| --- | --- | --- |
| Initial observed activity | 9,216-byte HTTP download | Suspicious delivery; execution unverified |
| Internal communication | SMB administrative-share and service-control activity | Possible lateral movement; not confirmed execution |
| File access | RDP negotiation followed by SMB reads | Access to file-server data; successful RDP authentication not established |
| Outbound transfer | Approx. 2.3 MB HTTP request containing an archive | Transfer observed; authorization unknown |
| Additional host | Automated external SMB scanning | Firewall blocked all 240 observed external SMB attempts |

The outbound archive contained two potentially sensitive business documents, a README and padding. Content and filenames are deliberately not reproduced here.

## Response recommendations

- Isolate the three suspicious workstations and preserve endpoint evidence.
- Restrict unauthorized outbound transfers and review internal segmentation and privileged accounts.
- Centralize endpoint, firewall and authentication logs, correlate timestamps and develop behavior-based alerts.
- Request endpoint process and authentication telemetry to confirm execution and lateral movement.

The original executive presentation communicated the investigation scope, findings, impact, limitations and recommended actions.

## Evidence to accompany this write-up

- Redacted evidence-integrity check.
- An original sanitized incident timeline (no personnel, real addresses or raw payloads).
- Wireshark packet details supporting the download or transfer, with sensitive fields masked.
- Firewall block count and correlation exhibit.
- Sanitized executive presentation, if permitted.

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

Network evidence does not identify the malware family, execution mechanism, human operator or authorization of the transfer. The original report is marked confidential; it and the underlying evidence are not included here.

## What I learned

A defensible SOC investigation uses multiple data sources, preserves evidence, communicates confidence and separates a confirmed event from an inferred attacker objective.

