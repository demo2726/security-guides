# SIFT Digital Forensics Workstation Setup

**Context:** IA428 · Fall 2026 · Authorized academic/training environment  
**Scope:** Implemented analysis environment

Configured SIFT Workstation in a virtual machine and validated access to the tools and evidence required for disk, Registry and memory analysis.

## Tools and skills

SIFT Workstation, VirtualBox, Autopsy, RegRipper, Volatility 3, Linux, DNS troubleshooting

## Environment setup

Loaded the case disk image in Autopsy, tested RegRipper against an exported SYSTEM hive, and validated Volatility 3 using the Windows information plugin.

## Troubleshooting

- Shared-folder access failed despite host configuration; I manually mounted the virtual shared folder and verified evidence accessibility.
- Volatility could not download matching Windows symbols; I diagnosed DNS resolution, corrected the resolver configuration and verified that symbols could be retrieved.
- I separated evidence access and tool operation from the later analysis workflow.

## Evidence to accompany this write-up

- SIFT desktop and tool inventory.
- Autopsy evidence source view without case identities.
- RegRipper SYSTEM output and Volatility windows.info with identifiers removed.

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

The setup exercise establishes tool readiness; it is not a claim that all forensic findings are validated or that network-enabled analysis is suitable for live malware execution.

## What I learned

Investigate filesystem access, permissions and DNS separately from forensic tool errors.

