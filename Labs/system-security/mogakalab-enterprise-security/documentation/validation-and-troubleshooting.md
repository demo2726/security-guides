# Validation and troubleshooting notes

[Return to project](../README.md)

This document summarizes the troubleshooting and validation approach from the IA462 report and edited walkthrough. It does not include university access instructions or credentials.

| Dependency | Problem or risk | Validation approach |
| --- | --- | --- |
| Virtual hardware | VM adapter assignment and driver issues | Inspect guest status, driver recognition, NIC and link state; compare role and subnet. |
| Routing and firewall | Linux lease without expected connectivity; broad testing rules | Check interface assignment, gateway, routing and rule source; retest only authorized traffic. |
| DNS and identity | Domain discovery and join failures | Resolve DC01, check domain membership, verify SSSD and test trust. |
| Group Policy | Configured policies are not identical to effective settings | Inspect configured GPO, then validate secure channel, firewall profiles and RDP service. The recorded gpresult query returned Access Denied. |
| PKI | CSR transfer, account-context and chain issues | Confirm issuer and subject, trusted public certificate placement and certification path. Do not distribute private keys. |
| Log timing | Historical Windows events visible but fresh events missing | Review time synchronization and compare event time against search range, then create a benign marker. |
| Central logging | A listening port does not prove ingestion | Verify actual source inventory and retrieve known recent test events from the index. |

## Evidence snapshots

- Earlier IA462 logging report: **243,096** historical events, ten host/source/sourcetype combinations, three source systems.
- December 22 edited walkthrough: **639,348** events, ten combinations, three source systems.
- Recorded recent test: **two** events, one Windows Application marker and one Linux syslog marker.

Counts are time-bound observations of recorded searches, not unique security incidents or validated alerts.

## Next controls

Refine firewall rules; add a second domain controller only after planning replication; isolate the root CA offline; plan revocation, backup and recovery; use authenticated encrypted log delivery and retention; build and test selected detections against benign, authorized test events.
