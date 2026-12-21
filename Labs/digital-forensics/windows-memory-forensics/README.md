# Windows Memory Forensics with Volatility 3

**Context:** IA428 Project 3 · Fall 2026 · Authorized academic/training environment  
**Scope:** Completed memory examination and cross-artifact correlation

Analyzed a Windows physical memory capture using Volatility 3, compared process enumeration methods and correlated memory artifacts with disk and Registry findings.

## Tools and skills

Volatility 3, Windows memory, Process enumeration, SIDs, Handles, File objects, Network artifacts, Evidence hashing

## Integrity and process comparison

The starting and ending recorded MD5 digests of the memory image matched the reference. windows.info identified Windows build 17763, consistent with prior disk/Registry analysis.

| Enumeration | Unique PIDs recorded in final Project 3 report |
| --- | ---: |
| pslist | 135 |
| psscan | 137 |
| pstree | 27 |

The scan returned duplicate records for some PIDs; the tree output omitted 108 PIDs listed by pslist. Repeated tree output reproduced the discrepancy. These differences warranted interpretation rather than treating every discrepancy as a hidden process.

## Workflow

Reviewed process lists, scan results, tree output, command lines, ownership/SIDs, network endpoints, handles, file objects, loaded modules and Registry data. Correlated session activity and application startup with earlier disk and Registry artifacts, and examined evidence related to encryption and cleanup software.

## Evidence to accompany this write-up

- Redacted windows.info system baseline.
- pslist/psscan/pstree comparison with names/SIDs minimized.
- Anonymized process ownership or application startup correlation.
- Memory image digest comparison (only if redistribution permitted).

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

One memory snapshot does not describe all past or future activity. Scan artifacts may be stale, and tool output can be incomplete. A driver or process name does not prove malicious behavior.

## What I learned

Cross-check enumeration methods, record tool limitations and connect memory observations to independent disk/Registry artifacts.

