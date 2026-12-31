# SIFT Digital Forensics Workstation Setup

**Context:** IA428 Lab 1 · Fall 2026 · Authorized training environment

I configured a SIFT Workstation VM and verified access to the forensic tools and training evidence required for later disk, Registry and memory analysis.

[IA428 portfolio index](../IA428-portfolio-index.md) · [Validation matrix](documentation/setup-validation.md) · [Evidence handling checklist](documentation/evidence-handling.md)

## Environment and tool validation

| Component | Recorded validation |
| --- | --- |
| SIFT Workstation / VirtualBox | Virtual forensic environment configured |
| Autopsy | Course case disk image loaded |
| RegRipper | Output from exported SYSTEM hive reviewed |
| Volatility 3 | Windows information plugin produced output after symbol-access troubleshooting |
| Shared folder | Manual mount restored evidence accessibility |

## Troubleshooting experience

**Shared-folder access:** The folder was configured on the host but its contents were not accessible inside the VM. I diagnosed the guest shared-folder setup, loaded the relevant guest support, prepared a mount location, mounted the shared folder and verified the evidence files could be accessed.

**Volatility symbols:** The tool was present, but appropriate symbol retrieval failed due to DNS resolution. I corrected resolver configuration, retested name resolution and verified Volatility could retrieve the required symbols and produce Windows information output.

These were environment and tool-readiness problems. Successful tool output was not proof of the correctness of every later forensic conclusion.

## Evidence and scope

Source: original IA428 Lab 1 report with recorded setup screenshots and troubleshooting narrative. This documentation does not expose the original host paths, DNS addresses or case data. No VM was reconfigured or retested during portfolio packaging. Do not use a network-connected forensic workstation to execute suspicious material.

## What I learned

Test directory access, permissions and connectivity separately from analysis tool errors. Preserve the source evidence and record each change made to the analysis environment.
