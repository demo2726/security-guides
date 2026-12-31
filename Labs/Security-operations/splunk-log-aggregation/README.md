# Splunk - Centralized Windows, Linux and Firewall Logging

**Dickson Mogaka | Eastern Michigan University | IA462 | Fall 2026**  
**Scope:** Authorized academic lab; verified centralized log collection, not a production SIEM deployment.

I deployed Splunk Enterprise on Ubuntu in MogakaLab to collect Windows domain controller events, Linux authentication and system logs, and pfSense firewall telemetry in one searchable index. The project demonstrates log onboarding, source coverage, troubleshooting, and end-to-end verification.

[Project summary (PDF)](report/log-aggregation-summary.pdf) · [Evidence gallery](screenshots/README.md) · [SPL search library](searches/README.md) · [Troubleshooting case study](documentation/troubleshooting.md) · [MogakaLab full project](../../system-security/mogakalab-enterprise-security/)

## Results at a glance

| Observation | Result | Evidence |
| --- | ---: | --- |
| Reporting source systems | 3 | [Dec 6 inventory](screenshots/01-historical-source-inventory.png) |
| Host/source/sourcetype combinations | 10 | [Dec 6 inventory](screenshots/01-historical-source-inventory.png) |
| Historical events (Dec 6, all time) | 243,096 | [Dec 6 inventory](screenshots/01-historical-source-inventory.png) |
| Events (Dec 6, separate 15-minute inventory) | 232 across all three systems | [Recent activity](screenshots/02-recent-three-source-activity.png) |
| Historical events (Dec 22, all time) | 639,348 | [Later walkthrough](screenshots/06-later-inventory.png) |
| Controlled validation (Dec 22, 15 minutes) | 2 matching benign events: Windows and Linux | [Marker search](screenshots/07-later-end-to-end-markers.png) |

These are observations at distinct times and with distinct search scopes. They are event volumes, not incident counts or attack detections.

## Collection architecture

![Splunk log aggregation architecture](architecture/log-aggregation-flow.png)

The Splunk Enterprise 9.3.1 instance on Ubuntu hosted the receiver, indexer and search interface. The Windows and Linux Universal Forwarders sent events on TCP 9997; pfSense sent remote syslog to UDP 5514. All project searches used the main index.

| Platform | Data collected | Collection method |
| --- | --- | --- |
| Windows Server / DC01 | Security, System, Application, Setup, Directory Service, DNS Server, DFS Replication | Universal Forwarder |
| Ubuntu utility server | /var/log/auth.log and /var/log/syslog | Universal Forwarder |
| pfSense firewall | System and firewall events, including blocked filterlog traffic | Remote UDP syslog |

## Search and monitoring evidence

### 1. Source coverage

The all-time inventory query confirms which host, source and sourcetype combinations reached the index.

```spl
index=main
| stats count by host source sourcetype
| sort host source
```

![December 6 source inventory](screenshots/01-historical-source-inventory.png)

### 2. Fresh delivery across platforms

Repeating the inventory with the **Last 15 minutes** picker returned 232 events from Windows, Linux and pfSense. This addresses a different question from historical coverage: whether recent data is searchable.

![Recent events from three systems](screenshots/02-recent-three-source-activity.png)

### 3. Controlled endpoint tests

- [Windows Application marker](screenshots/03-windows-test-event.png): a deliberately generated event was found after correcting the DC01 clock.
- [Linux syslog marker](screenshots/04-linux-test-event.png): an intentionally generated logger message was retrieved.
- [pfSense filterlog evidence](screenshots/05-pfsense-firewall-events.png): actual firewall records attributed to the UDP input, including blocked traffic. Raw address lines have been masked.
- [December 22 repeat verification](screenshots/07-later-end-to-end-markers.png): a recent search found one Windows and one Linux marker.

These tests establish collection and retrieval, not automated detection of an attack.

## Troubleshooting case study

The most important issue was that Windows events appeared in all-time searches but not in recent searches. TCP reachability and historical data showed that the forwarding path worked. I investigated timestamps and time policy, corrected the PDC emulator's upstream time configuration, and generated a fresh Application event that appeared within the recent search window.

I also isolated a missing Linux auth.log input despite successful syslog forwarding, verified the file was readable by the forwarder service account, and added the missing monitor. DNS resolution and platform-specific installation issues were diagnosed separately.

See [validation and troubleshooting](documentation/troubleshooting.md) for the full diagnostic sequence and [observed source counts](documentation/observed-source-counts.csv) for the original inventory transcribed with role-based host labels.

## SPL library

The [search library](searches/README.md) separates queries documented during the lab from new suggested detection and monitoring exercises. The latter have not been executed or validated in this environment.

## Demonstration

[Watch the MogakaLab technical walkthrough](https://www.youtube.com/watch?v=H1ZdWlnmduo). The walkthrough includes the Splunk inventory, firewall syslog and end-to-end validation.

## Limitations and future improvements

- Splunk Enterprise was used; the separate Splunk Enterprise Security application was not installed.
- pfSense's remote UDP syslog was unencrypted. Encrypted forwarder transport and HTTPS for Splunk Web were not established in the lab.
- Firewall records used the generic syslog sourcetype; dedicated pfSense parsing and normalization were not verified.
- Alerting, automated detections, SOAR, retention, backup recovery, high availability and production scalability were not verified.
- Next steps: encrypted log transport, explicit access roles, source health monitoring, tested detection rules and a triage workflow.

**Evidence note:** Selected report screenshots are cropped to the relevant Splunk view; address lines in firewall evidence are masked. Two later images come from the walkthrough. Lab-only names and internal addresses remain where needed to interpret results. The original academic report and raw logs are withheld pending publication review.
