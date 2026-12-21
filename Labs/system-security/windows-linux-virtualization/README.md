# Windows and Linux Infrastructure Provisioning

**Context:** IA462 · Fall 2026 · Authorized academic/training environment  
**Scope:** Implemented guest installation and troubleshooting

Built the virtual operating-system foundation for MogakaLab. Documented installations of Windows Server 2025, Ubuntu 24.04 LTS and a Windows 11 test client in the course-provided Proxmox environment.

## Tools and skills

Proxmox VE, Windows Server, Windows 11, Ubuntu, VirtIO, IPv4, DNS, PowerShell, Linux CLI

## Build workflow

- Provisioned guest CPU, memory, virtual disks and NICs using installation ISOs.
- Installed the Windows server roles on separate guest systems intended for directory, utilities and certificates.
- Prepared Linux utility and log collection hosts.
- Documented guest operating system installation and verified network access.

## Troubleshooting

| Symptom | Diagnostic approach and correction |
| --- | --- |
| Windows cannot see virtual disk or NIC | Check virtual hardware versus guest drivers; install appropriate VirtIO drivers |
| Guest gets address but cannot reach Internet | Check gateway, routing and firewall rules |
| Network connection works but names fail | Separate DNS resolution from IP reachability |
| Domain join cannot discover domain | Use AD-aware DNS and verify service records before retrying enrollment |

This work provided reproducible runbooks rather than simply screenshots of successful installations.

## Evidence to accompany this write-up

- Proxmox guest configuration (remove host, VM ID and management access details).
- Windows network adapter and IP configuration after driver installation.
- Linux route and DNS verification.

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

The lab used infrastructure allocated by the course; it was not a production migration, availability test or independent physical hardware deployment.

## What I learned

Validate each dependency independently: virtual hardware, OS drivers, addresses, routes, DNS, and finally service reachability.

