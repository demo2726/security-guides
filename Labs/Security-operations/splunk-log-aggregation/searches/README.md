# SPL search library

Use the Splunk Search & Reporting app in an authorized lab only. These searches assume index=main and the source names documented in this project. The files contain search text, not application configuration.

## Documented during the IA462 build

| File | Time selection | Evidence / purpose |
| --- | --- | --- |
| [Source inventory](01-source-inventory.spl) | All time, then Last 15 minutes | [Historical](../screenshots/01-historical-source-inventory.png) and [recent](../screenshots/02-recent-three-source-activity.png) coverage |
| [Windows channels](02-windows-channel-inventory.spl) | All time | Report documents seven Windows log channels |
| [Windows marker](03-windows-test-event.spl) | Last 15 minutes at test time | [Controlled event](../screenshots/03-windows-test-event.png) |
| [Linux marker](04-linux-test-event.spl) | Last 15 minutes at test time | [Controlled event](../screenshots/04-linux-test-event.png) |
| [Firewall input](05-firewall-events.spl) | Appropriate investigation range | [UDP filterlog records](../screenshots/05-pfsense-firewall-events.png) |

Historical markers will not match a current Last 15 minutes search unless regenerated; select the archived time window to reproduce the original evidence. Source fields may vary across lab versions.

## Suggested next-step searches - not yet validated

| File | Intended use |
| --- | --- |
| [Windows failed logons](06-example-windows-failed-logons.spl) | Summarize Windows Security EventCode 4625 by host |
| [Linux log coverage](07-example-linux-log-coverage.spl) | Check auth.log and syslog coverage over the selected time interval |
| [Latest event by source](08-example-source-freshness.spl) | Identify source last-seen timestamps; investigate unexpected gaps |

The latter searches are illustrative starting points, not deployed detections or verified findings. Verify source fields, time ranges, expected source inventory, false positives and appropriate thresholds before using them for alerting. A quiet or missing source is not necessarily an attack. A failed logon is not by itself proof of compromise.
