# MogakaLab — Enterprise Security Administration & SOC Monitoring

**Dickson Mogaka | Eastern Michigan University | IA462 | Fall 2026**

MogakaLab is an enterprise-style virtual cybersecurity lab built in an authorized academic environment. I designed an expandable six-zone network and implemented a working two-segment environment with centralized identity, certificate trust and security telemetry.

[Project summary (PDF)](report/mogakalab-portfolio-summary.pdf) · [Evidence gallery](screenshots/README.md) · [Architecture diagrams](architecture/README.md) · [Validation and troubleshooting](documentation/validation-and-troubleshooting.md)

## Project Demonstrations

### Technical Walkthrough

A practical demonstration of the implemented MogakaLab
environment, including virtualization, firewall configuration,
Active Directory, certificate trust and Splunk monitoring.

[![Watch the MogakaLab demonstration](https://img.youtube.com/vi/H1ZdWlnmduo/hqdefault.jpg)](https://www.youtube.com/watch?v=H1ZdWlnmduo)

[Watch Technical Walkthrough on YouTube](https://www.youtube.com/watch?v=H1ZdWlnmduo)

### Academic Project Presentation — IA462

**Duration:** 12 minutes  
**Institution:** Eastern Michigan University  
**Semester:** Fall 2026  

My academic presentation explaining the MogakaLab enterprise
security project, its architecture, implementation and
security objectives.

[Watch Academic Presentation on Google Drive](https://drive.google.com/file/d/1vZic0FAY-iaD5SAl0NzH5sGYU6bxA2LL/view?usp=sharing)

## Architecture — implemented environment

![Implemented MogakaLab architecture](architecture/implemented-network-topology.png)

The working deployment ran on instructor-provided Proxmox VE. A virtual pfSense firewall connected the Windows LAN (192.168.1.0/24) and Linux OPT1 network (192.168.2.0/24). DC01 was the single active domain controller; CA01 hosted the root CA, UTIL01 the Windows issuing CA, and lin-log hosted Splunk Enterprise. A Windows 11 test workstation and Ubuntu utility system supported validation.

The original [six-zone design](architecture/proposed-six-zone-design.png) was a proposal, not the network actually deployed. WAN details, school management identifiers and credentials are intentionally omitted.

## Outcomes and supporting evidence

| Component | Outcome | Evidence |
| --- | --- | --- |
| Virtualization | Inspected guest resource status and VM configuration | [Proxmox view](screenshots/01-proxmox-resource-summary.png) |
| Network segmentation | WAN/LAN/OPT1 assignments; both internal interfaces up | [Assignments](screenshots/02-pfsense-interface-assignments.png), [internal status](screenshots/03-pfsense-internal-status.png) |
| Identity and DNS | Active Directory computer objects and internal DNS records | [AD](screenshots/04-ad-computer-objects.png), [DNS](screenshots/05-dns-records.png) |
| Linux integration | SSSD active; DC01 name resolution; domain trust validated on the utility host | [Linux trust](screenshots/06-linux-domain-trust.png) |
| Policy | Certificate trust policy configured; client secure channel and firewall profiles verified; RDP service running | [GPO](screenshots/07-group-policy.png), [client checks](screenshots/08-domain-client-validation.png) |
| PKI | Root and subordinate authorities; pfSense intermediate chain reports OK | [Root](screenshots/09-root-ca.png), [issuing CA](screenshots/10-issuing-ca.png), [chain](screenshots/11-certificate-path.png) |
| Centralized logging | Windows event channels, Linux authentication/syslog and pfSense syslog indexed | [Source inventory](screenshots/12-splunk-inventory.png), [firewall source](screenshots/13-pfsense-syslog.png) |
| SOC workflow validation | One Windows and one Linux benign test event retrieved in a recent Splunk search | [End-to-end test](screenshots/14-end-to-end-markers.png) |

## Certificate trust

![Two-tier PKI](architecture/certificate-authority-hierarchy.png)

The MogakaLab root CA signed two directly subordinate authorities: the pfSense intermediate CA and the Windows enterprise issuing CA. The earlier course report documented a manually enrolled computer certificate; the later recording instead verifies the pfSense intermediate certificate path on the inspected system.

## Centralized logging and end-to-end validation

![Log collection flow](architecture/centralized-logging-flow.png)

The Windows and Ubuntu utility forwarders used TCP 9997. pfSense forwarded syslog to UDP 5514. The earlier course report recorded **243,096 historical events** across ten host/source/sourcetype combinations. The later December 22 recording shows **639,348 events** in its all-time inventory; these are different snapshots of a growing index, not conflicting measurements.

![Two recent test events, one per host](screenshots/14-end-to-end-markers.png)

After investigating time synchronization on the domain controller, I generated benign test events and retrieved both in a recent search. This demonstrates the collection and retrieval workflow, not automated detection or incident response.

## Component write-ups

- [pfSense network segmentation](../pfsense-network-segmentation/)
- [Windows and Linux provisioning](../windows-linux-virtualization/)
- [Active Directory and Group Policy](../active-directory-group-policy/)
- [Enterprise PKI](../enterprise-pki/)
- [Splunk log aggregation](../../Security-operations/splunk-log-aggregation/)

## Troubleshooting highlights

- Resolved virtual adapter, gateway and firewall-policy issues by validating interfaces, network role and routing.
- Diagnosed DNS and domain-enrollment issues through service and trust checks.
- Investigated account context and certificate-chain failures before retesting.
- Corrected Windows time synchronization after historical events were available but recent searches were incomplete.

## Scope and future improvements

This is an instructional lab, not a production deployment. The recorded internal firewall rules were broad; least-privilege rules are future work. The root CA was online. The recorded computer-scope gpresult check returned **Access Denied**, so it did not independently establish effective GPO application.

Planned improvements include completing six-zone segmentation, redundant domain services, protected offline root CA, encrypted log transport, retention, MFA, detection engineering and response exercises. The lab uses Splunk Enterprise, not Splunk Enterprise Security.

Only selected, non-sensitive evidence is included. Review publication permissions and all visual evidence before sharing.
