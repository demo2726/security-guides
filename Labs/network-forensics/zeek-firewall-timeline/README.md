# Zeek and Firewall Log Timeline Correlation

**Context:** IA473 · Fall 2026 · Authorized academic/training environment  
**Scope:** Completed timeline and location-awareness lab

Combined Zeek connection, DNS and TLS logs with firewall events, normalized timestamps to UTC and investigated differences between logged and captured activity.

## Tools and skills

Zeek, Wireshark, conn.log, dns.log, ssl.log, Firewall records, Time normalization, IP attribution

## Correlation method

1. Generated and examined Zeek connection, DNS and TLS records.
2. Converted local EDT timestamps to UTC, including the date rollover.
3. Matched DNS answers to TLS destinations and compared firewall versus Zeek timestamps.
4. Built a combined chronological event register and separated start time from end/log time.

## Measured findings

Zeek listed 15 TCP/UDP connections, including three established TLS 1.3 sessions. The firewall recorded 13 workstation entries, including an event before the packet capture began and denied DNS-related attempts. The combined register contained 20 events.

Provider identities were supported by DNS and lookup results. Anycast made physical server location uncertain. A denied connection followed by an allowed connection was observed, but the same initiating process could not be established.

## Evidence to accompany this write-up

- Redacted conn.log, dns.log and ssl.log excerpts.
- A UTC-conversion example including midnight rollover.
- Combined event timeline with addresses anonymized.

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

IP geolocation is approximate and can be misleading for anycast. The capture did not include all firewall events or establish the original start of activity; endpoint logs would be needed for process attribution.

## What I learned

Time normalization and source coverage matter more than matching records solely by superficial timestamp similarity.

