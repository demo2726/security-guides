# MogakaLab — Enterprise Security Administration

**Context:** IA462 · Fall 2026 · Authorized academic/training environment  
**Scope:** Implemented training environment; larger architecture proposed

Designed and built a virtual environment that simulates core enterprise infrastructure, connecting networking, identity, certificate trust and centralized monitoring. This is my integrated semester project, rather than a claim to have deployed a production enterprise.

## Tools and skills

Proxmox VE, pfSense, Windows Server 2025, Ubuntu 24.04 LTS, Active Directory, DNS, Group Policy, AD CS, Splunk Enterprise

## Architecture

The initial design called for six zones: management, Windows, Linux, servers, SOC/logging and DMZ. The working build used WAN plus two internal networks, Windows and Linux. Three Windows Server 2025 virtual machines and two Ubuntu 24.04 LTS systems provided the main services; a Windows 11 workstation was used for policy testing.

```mermaid
flowchart TB
  WAN[WAN / lab uplink] --> FW[pfSense virtual firewall]
  FW --> WIN[Windows segment]
  FW --> LIN[Linux segment]
  WIN --> DC[AD DS and DNS]
  WIN --> CA[Root CA and Windows issuing CA]
  WIN --> PC[Windows 11 test client]
  LIN --> UTIL[Linux utilities]
  LIN --> SPL[Splunk Enterprise]
  DC -. event forwarding .-> SPL
  UTIL -. event forwarding .-> SPL
  FW -. syslog .-> SPL
```

## Implementation and validation

| Component | Demonstrated outcome |
| --- | --- |
| Virtualization | Windows and Ubuntu guest deployment; virtual NIC and storage driver troubleshooting |
| Router/firewall | WAN and two internal segments, routing and connectivity checks |
| Identity | Active Directory, internal DNS and Windows client trust; verified Linux enrollment |
| Policy | Domain time policy and RDP policy, with Windows Firewall retained |
| PKI | Two-tier hierarchy, trusted pfSense HTTPS and a manually enrolled Windows computer certificate |
| Logging | Three source systems, ten host/source/sourcetype combinations and 243,096 historical events in the documented inventory |

The final logging check included recent records from the firewall, Linux utility host and Windows domain controller.

## Project components

- [Network and firewall design](../pfsense-network-segmentation/)
- [Windows and Linux provisioning](../windows-linux-virtualization/)
- [Active Directory and Group Policy](../active-directory-group-policy/)
- [Two-tier PKI and certificate trust](../enterprise-pki/)
- [Splunk centralized log aggregation](../../security-operations/splunk-log-aggregation/)

## Evidence to accompany this write-up

- Sanitized network architecture diagram (actual deployment, not proposed six zones).
- Proxmox VM overview with infrastructure identifiers removed.
- Splunk multi-source inventory or recent events view.
- Trusted certificate path and policy verification.

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

The full six-zone design, redundant DCs, offline root CA, automated detections, encrypted log transport, MFA and enterprise privileged-access management were future work. Domain membership was independently verified for at least one Ubuntu host; individual membership of the logging VM was not established in the earlier AD runbook.

## What I learned

Infrastructure security is a dependency chain: addressing and routing enable DNS; DNS and time enable identity; identity enables policy and trust; reliable timestamps and forwarding enable analysis.

