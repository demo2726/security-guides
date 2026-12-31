# Cisco Packet Tracer — Networking Lab Portfolio

**Context:** IT 150 · Fall 2026 · Authorized academic simulation  
**Purpose:** Document practical networking and security skills, from addressing and switching to routing and access-layer security.

This index follows the existing repository lab-folder order and the course's graded lab list. The write-ups are retrospective learning summaries, not step-by-step answers to instructor assessments. Individual lab names and submission status were checked against the course list and filenames in the author's original archive; the Packet Tracer activity files were not opened or re-executed here.

## Lab progression

| Lab | Focus |
| --- | --- |
| [Week 3: IPv6 addressing](01-week-03-ipv6/README.md) | IPv6 |
| [Week 4: Basic device configuration and switching](02-week-04-basic-device-and-switching/README.md) | Cisco IOS, switching |
| [Module 5: VLANs and trunking](03-module-05-vlans-and-trunking/README.md) | VLAN segmentation |
| [Module 6: Inter-VLAN routing](04-module-06-inter-vlan-routing/README.md) | Layer 3 routing |
| [Module 7: DHCPv4](07-module-07-dhcpv4/README.md) | Address assignment |
| [Module 9: Switch security](08-module-09-switch-security/README.md) | Port security, STP protections |
| [Module 10: WLAN configuration](09-module-10-wlan-configuration/README.md) | Wireless networking |
| [Module 12: IPv4/IPv6 static and default routes](10-module-12-ipv4-ipv6-static-default-routes/README.md) | Static, default and floating routing |

## How to explore

Each lab describes its goal, concepts, validation approach, and suggested evidence. The inspection commands are examples to use on compatible devices within an authorized Packet Tracer lab; they are not transcripts of tests already completed.

- [Verification and screenshot checklist](verification-checklist.md)
- [Network security project overview](../network-security/cisco-packet-tracer-networking/README.md)

## Publication note

The original ZIP contains 18 .pka activity files, including alternate versions and midterm/final assessment files. This documentation package keeps the original archive separate and does not republish activity files, embedded answer checks or numeric grades. Before publishing any activity file already in the repository, obtain permission from the instructor or rights holder and review the file for sensitive information. Prefer a separately built, self-authored .pkt topology for public demonstrations.

The folder numbering preserves existing repository paths; gaps are intentional. No claim is made that all practical exercises were flawless or that new tests were run for this portfolio.

## What I learned

Network security depends on foundational network behavior. Check actual interface state, VLAN assignments, routing tables, DHCP bindings, permitted connectivity and relevant security controls rather than assuming that a configuration command succeeded.
