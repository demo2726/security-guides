# ARP Packet Capture and Behavioral Analysis

**Context:** IA473 · Fall 2026 · Authorized academic/training environment  
**Scope:** Completed basic packet-capture report

Analyzed a short ARP capture with Wireshark to characterize protocols, addressing, broadcast behavior and traffic rate.

## Tools and skills

Wireshark, ARP, Ethernet, Protocol hierarchy, Endpoint analysis, PCAP, Statistics

## Measured results

| Metric | Observed result |
| --- | ---: |
| Captured Ethernet frames | 622 |
| ARP requests | 622 |
| Observed ARP replies | 0 |
| Distinct Ethernet source MACs | 1 |
| Distinct ARP sender IPv4 fields | 9 |
| Duration | 28.969 seconds |
| Average packet rate | approximately 21.5/s |

All captured frames used the broadcast Ethernet destination.

## Interpretation

The sustained request rate and changing ARP sender/target fields were consistent with automated or specially generated traffic. The capture alone did not establish malicious intent, whether targets were active, or that distinct ARP sender fields represented distinct physical devices.

## Evidence to accompany this write-up

- Wireshark Capture File Properties.
- Protocol Hierarchy showing ARP.
- An anonymized ARP request with Ethernet and ARP fields expanded.
- I/O graph or rate view.

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

The original report did not independently verify SHA-1/SHA-256 or the packet display time zone. These values should not be claimed as verified.

## What I learned

Do not equate an address field with a device identity; distinguish anomalous behavior from proven malicious intent.

