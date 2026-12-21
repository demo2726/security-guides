# Windows Registry and User Activity Investigation

**Context:** IA428 Project 2 · Fall 2026 · Authorized academic/training environment  
**Scope:** Completed Registry correlation with documented evidence gaps

Examined exported Registry hives to establish system identity, associate user accounts with activity and test earlier disk-based findings about application use.

## Tools and skills

RegRipper, Registry artifacts, SAM, SYSTEM, SOFTWARE, NTUSER.DAT, UsrClass.dat, BAM, UserAssist, MD5

## Baseline and correlation

Identified Windows 10 Pro 1809, built a local-account/profile baseline, reviewed installation and time-zone data, and linked account activity through SID and ProfileList records.

| Artifact | Use in this examination |
| --- | --- |
| SAM and ProfileList | Correlate account records, profile paths and SIDs |
| UserAssist | Shell-associated application activity |
| BAM | SID-associated executable activity and timestamps |
| Uninstall keys | Installation/configuration evidence |
| Run keys | Startup configuration, not proof of execution |

I compiled a chronological evidence workbook and retained links back to source output.

## Selected findings

Multiple Registry sources supported installation and use of TrueCrypt and CCleaner. Evidence also raised a separate image-concealment hypothesis. Registry timestamps were interpreted according to their artifact type, rather than assuming every key LastWrite represents execution.

## Evidence to accompany this write-up

- Sanitized RegRipper system baseline.
- A redacted UserAssist/BAM correlation example.
- Evidence workbook with identifying data removed.

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

Installed software and execution artifacts do not prove a particular file was encrypted or cleaned. The Project 2 report explicitly identified gaps in original disk-image hash records and complete Autopsy export details.

## What I learned

Corroborate program execution with multiple independent artifacts and distinguish installation state from execution evidence.

