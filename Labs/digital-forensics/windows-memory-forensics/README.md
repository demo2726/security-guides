# Windows Memory Forensics with Volatility 3

**Context:** IA428 Project 3 · Fall 2026 · Authorized academic case

I examined a saved Windows physical-memory capture with Volatility 3 and compared process enumeration techniques. I checked system baseline, account/session context, runtime application state, loaded modules and other memory artifacts, then compared findings with earlier disk and Registry evidence.

[IA428 portfolio index](../IA428-portfolio-index.md) · [Process enumeration counts](evidence/process-enumeration.csv) · [System baseline](evidence/system-baseline.csv) · [Evidence interpretation](documentation/evidence-matrix.md)

## Rechecked saved process outputs

| Plugin | Parsed rows | Unique PIDs |
| --- | ---: | ---: |
| pslist | 135 | 135 |
| psscan | 150 | 137 |
| pstree | 27 | 27 |

![Rechecked row and unique PID counts from saved output](evidence/process-enumeration.png)

- 13 duplicate scan rows were present (150 total rows minus 137 unique PIDs).
- Two unique PIDs appeared only in psscan, with recorded exit times before capture.
- All 27 tree PIDs occurred in pslist. The remaining 108 listed PIDs did not appear in the saved tree. Repeated tree output reproduced the discrepancy.

These differences are important validation findings, but do not establish hidden malware. Scan output may include terminated-process remnants or duplicate recoveries. Tree output was incomplete relative to the list.

## System baseline

Stored windows.info output identifies a 64-bit Windows NT 10 system, build 17763, four processors, with system capture time 2019-02-02 02:33:34 UTC. It is consistent with Project 2's Windows 10 Pro 1809 Registry baseline.

The stored Project 3 memory start/end MD5 records match each other. The original Project 3 report states that they also matched the expected reference; this package rechecked record equality, not image bytes.

## Cross-artifact examination

- Process tokens and session data supported association with the principal local account, without establishing the identity of the physical user.
- A TrueCrypt driver was present as a loaded module/driver and service, but no specific mounted container was established.
- CCleaner was present in monitoring mode with corroborating startup artifacts; monitoring does not prove specific file deletion.
- Symbol validation failed for a scheduled-task plugin, so task execution remained unresolved.

## Reproducibility

The [capstone's existing offline verification helper](../windows-forensics-capstone/analysis/recount_exported_evidence.py) recounts the saved process outputs and comparison records from the privately retained submission archive. The private archive is not included. The visual above is derived from record counts, not a Volatility screenshot.

Source: Project 3 report and saved text outputs in the later Project 4 submission archive (pslist, psscan, pstree, windows.info and P3 memory digest records). No original memory image was reanalyzed; recovered data, PIDs, SIDs, paths, private messages and hashes are withheld.
