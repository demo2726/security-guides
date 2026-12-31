# Firewall Log Triage and IDS/IPS Analysis

**Context:** IA473 · Fall 2026 · Authorized simulated incident case preparation

I profiled firewall events, compared log timestamps with packet captures and evaluated behavior-based detection ideas. The exercise prepared me for the [full network incident capstone](../network-incident-capstone/).

## Reported log profile

| Policy/action | Count |
| --- | ---: |
| LAN-OUT allow | 558 |
| LAN-OUT drop | 241 |
| WAN-IN drop | 14 |
| Total event records | 813 |
| Distinct internal source addresses | 7 |

![Firewall policy and action counts, derived from the completed report](evidence/firewall-policy-counts.png)

[Aggregate CSV](evidence/policy-action-counts.csv) · [Detection triage matrix](documentation/detection-triage.md) · [Offline count utility](analysis/README.md)

In the outbound policy, 558 of 799 events (69.84%) were allowed. These are event counts, not unique connections or confirmed successful application sessions.

## Correlation

The completed Week 14 report recorded an anchor comparison between firewall line 2 and packet frame 1 with a zero-second difference at the compared time. That supports alignment at the anchor, not proof of zero clock drift or identical log/packet semantics everywhere.

I compared source and destination patterns, port and protocol distributions, byte totals and relevant packet timelines. Rule-design work explored indicators of attack and compromise and potential benign explanations.

## Detection ideas

Reviewed classes of behavior such as unexpected inbound legacy services, unusual outbound NTP, rapid TCP SYN activity, atypical HTTP user agents, unusually large outbound requests and legacy SMB negotiation. The accompanying matrix is a general defensive triage guide, not the instructor's detection rules or a production-ready ruleset.

## Limitations

Source: completed IA473 Week 14 firewall/IDS worksheet (log profile, clock-anchor comparison, interpretation and detection exercise). Figures and data are derived from its recorded totals; original logs were not independently re-analyzed during this packaging. Source logs and instructor assessment content remain private. No detection-efficacy, prevention or production-scale claims are made.
