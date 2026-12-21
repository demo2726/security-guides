# Active Directory and Group Policy Administration

**Context:** IA462 · Fall 2026 · Authorized academic/training environment  
**Scope:** Implemented and validated core directory and policy services

Built a Windows Server Active Directory forest in the virtual lab, configured internal DNS, enrolled member systems, and tested centrally managed Windows policies.

## Tools and skills

Windows Server 2025, AD DS, AD-integrated DNS, Group Policy, PowerShell, Kerberos, realmd, SSSD

## Identity deployment

- Installed AD DS and DNS on a dedicated domain controller and promoted it into a new forest.
- Verified domain and forest discovery, domain services and DNS records.
- Joined Windows member systems and validated the Windows 11 secure channel.
- Enrolled the Ubuntu utility system through realmd/SSSD, verified identity lookup and validated the join using adcli.

## Group Policy and validation

| Policy | Purpose |
| --- | --- |
| Domain time configuration | Align Windows members with the domain time hierarchy |
| Remote Desktop configuration | Enable remote administration with Windows Firewall retained |
| Later DC-specific time correction | Use an external time source for the PDC emulator to correct timestamp drift |

I used administrative verification such as Get-ADDomain, Get-ADForest, Test-ComputerSecureChannel, DNS queries and realm/adcli checks. The later logging lab demonstrated why time synchronization matters for security event correlation.

## Evidence to accompany this write-up

- Domain/forest verification with internal identities anonymized.
- Windows 11 secure-channel result.
- Ubuntu realm/adcli join verification.
- GPO settings and policy-result view.

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

Standard Windows GPO behavior was tested on Windows, not asserted for Ubuntu. A second domain controller, LAPS, MFA and advanced privileged-access management remained planned improvements.

## What I learned

Correct DNS and time before diagnosing authentication; confirm policy application on the client, not only existence in Group Policy Management.

