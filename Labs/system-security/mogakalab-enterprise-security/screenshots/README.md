# MogakaLab — Evidence gallery

These 14 screenshots are extracted from the edited 12:35 lab walkthrough. The timestamps refer to the local edited recording, not necessarily the published YouTube cut. Existing video masks were retained; additional opaque masks conceal a school management node, interface hardware identifiers and a school-assigned hostname. Lab-only private addresses and lab role names are retained for context.

[Return to project](../README.md)

| Evidence | Local video time | What the screenshot supports |
| --- | --- | --- |
| [01 — Proxmox resource summary](01-proxmox-resource-summary.png) | 01:43 | Inspected VM resource usage. High memory usage is visible; not a healthy-capacity claim. |
| [02 — pfSense interface assignments](02-pfsense-interface-assignments.png) | 02:23 | WAN, LAN and OPT1 interface roles; adapter identifiers masked. |
| [03 — pfSense internal status](03-pfsense-internal-status.png) | 02:41 | Both internal links up with the two observed lab gateway addresses. |
| [04 — AD computer objects](04-ad-computer-objects.png) | 04:20 | Computer objects visible in the domain. An object alone does not prove every host's current trust. |
| [05 — DNS records](05-dns-records.png) | 04:44 | Internal AD-integrated zone and host records. |
| [06 — Linux domain trust](06-linux-domain-trust.png) | 05:52 | Kerberos membership, active SSSD, DC01 resolution and successful adcli trust validation on the utility host. |
| [07 — Group Policy](07-group-policy.png) | 06:17 | Configured certificate-trust GPO with root and intermediate certificates. |
| [08 — Domain client validation](08-domain-client-validation.png) | 06:52 | Secure channel True, firewall profiles enabled, RDP service running. gpresult Access Denied is retained. |
| [09 — Root CA](09-root-ca.png) | 07:09 | Self-issued CA01 root certificate. |
| [10 — Windows issuing CA](10-issuing-ca.png) | 07:24 | Issuer details identify the MogakaLab root CA. |
| [11 — Certificate path](11-certificate-path.png) | 08:48 | The inspected pfSense intermediate chain reports certificate status OK. |
| [12 — Splunk source inventory](12-splunk-inventory.png) | 09:42 | Later all-time inventory: 639,348 events; ten source combinations. The earlier report recorded 243,096. |
| [13 — pfSense syslog](13-pfsense-syslog.png) | 10:28 | UDP 5514 syslog source recorded in Splunk; a snapshot count, not an attack count. |
| [14 — End-to-end markers](14-end-to-end-markers.png) | 11:44 | One recent Windows Application event and one Linux syslog test event. |

## Network and identity validation

![Internal interface status](03-pfsense-internal-status.png)

![Linux domain trust validation](06-linux-domain-trust.png)

## Certificate trust

![Verified pfSense intermediate certificate chain](11-certificate-path.png)

## Centralized monitoring

![Splunk source inventory](12-splunk-inventory.png)

![End-to-end benign test markers](14-end-to-end-markers.png)

These are actual walkthrough frames, not simulated screenshots. The results are limited to the inspected systems and recorded times. No claim of automated attack detection, production hardening or complete enterprise coverage is made.
