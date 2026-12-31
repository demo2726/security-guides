# Evidence gallery

Figures 1-5 come from the December 6, 2026 IA462 log aggregation report. Figures 6-7 are from the December 22 MogakaLab walkthrough. These are actual recorded observations, not simulated interface images.

| Figure | Source | What it demonstrates |
| --- | --- | --- |
| [01 - Historical inventory](01-historical-source-inventory.png) | Report | 243,096 events; 10 source combinations |
| [02 - Recent three-source activity](02-recent-three-source-activity.png) | Report | 232 events, five active combinations and all three sources in a 15-minute search |
| [03 - Windows test event](03-windows-test-event.png) | Report | One controlled Application event retrieved after time correction |
| [04 - Linux test event](04-linux-test-event.png) | Report | One controlled syslog message retrieved |
| [05 - Firewall events](05-pfsense-firewall-events.png) | Report | Blocked filterlog records arriving via UDP 5514 |
| [06 - Later inventory](06-later-inventory.png) | Walkthrough | 639,348 events, 10 source combinations |
| [07 - Later endpoint markers](07-later-end-to-end-markers.png) | Walkthrough | One Windows and one Linux controlled event in a recent search |

![Historical inventory](01-historical-source-inventory.png)

![Recent inventory](02-recent-three-source-activity.png)

![Windows test](03-windows-test-event.png)

![Linux test](04-linux-test-event.png)

![Firewall records with raw address lines masked](05-pfsense-firewall-events.png)

![Later all-time inventory](06-later-inventory.png)

![Later two-marker test](07-later-end-to-end-markers.png)

The report figures have been cropped to remove the university console and unrelated browser chrome. Firewall raw address lines are covered, while timestamps, source metadata and the block action are visible. The later walkthrough frames retain their existing presentation overlays. Lab-specific identifiers such as DC01, the utility hostname and private IPs remain. Review the exhibits and institutional sharing rules before publishing.
