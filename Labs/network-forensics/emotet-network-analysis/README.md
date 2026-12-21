# Emotet Network Traffic Investigation

**Context:** IA473 · Fall 2026 · Authorized academic/training environment  
**Scope:** Completed case report on a published malware-traffic training capture

Examined a March 2023 Emotet epoch 4 spambot capture to identify the affected workstation, download activity, external connections and mail traffic. Analysis was performed on network evidence, not by executing the malware.

## Tools and skills

Wireshark, PCAP, HTTP, DNS, SMTP, Network endpoints, IOC correlation, SHA-256

## Capture and correlation

| Metric | Reported result |
| --- | ---: |
| Packets | 75,547 |
| Duration | 15 min 30 s |
| Published C2 addresses observed in the capture | 16 |
| Distinct external mail destinations in the filtered view | 92 |

Verified the capture digest against the recorded file properties, reviewed HTTP download activity, inspected endpoint statistics, and compared observed destinations against the published training dataset indicators.

## Findings and response

The workstation requested a file from an external source, contacted destinations associated with the Emotet dataset, and produced extensive mail traffic. These observations support the spambot-investigation hypothesis. Recommended response: isolate the suspected endpoint, preserve evidence, examine endpoint execution and authentication telemetry, and restrict direct external mail delivery where unauthorized.

## Evidence to accompany this write-up

- Capture file properties and digest comparison.
- Sanitized HTTP download stream summary (no executable content).
- Protocol distribution or mail endpoint statistics.

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

Network evidence did not establish that every email was delivered, that credentials were stolen or that the host name/user identity was known. The dataset attribution is not a substitute for endpoint analysis.

## What I learned

Combine packet behavior with reputable contextual indicators; separate network observations from endpoint execution and impact.

