# Windows Digital Forensics Capstone — Multi-Artifact Correlation

**Context:** IA428 Project 4 · Fall 2026 · Authorized academic/training environment  
**Scope:** Completed capstone report using disk, Registry, memory and application artifacts

Combined three prior forensic phases into a cross-source reconstruction of account activity, application communications, file deletion and software use. Focused on confidence, competing explanations and reproducible evidence citations.

## Tools and skills

Autopsy, RegRipper, Registry Explorer, Volatility 3, NTFS metadata, SQLite, LevelDB, Prefetch, Hash comparison

## Evidence integration

| Source | Analytical contribution |
| --- | --- |
| Disk and Security.evtx | Account usage, file and browser evidence |
| Registry hives | System baseline, profile/SID attribution, application activity |
| Volatile memory | Process ownership, application state and cached evidence |
| NTFS metadata | File name, rename, overwrite and deletion sequence |
| Application data | Structured message context and cross-source corroboration |

The memory start and end records matched the expected reference; 21 ending disk segment digests matched historical ending values. Project 4 starting disk records were unavailable.

## Findings and confidence

- Strong support for attribution to a principal Windows account, not identification of the physical user.
- Structured application message evidence narrowed a previous draft-only interpretation; server-side delivery and physical authorship remained unresolved.
- File metadata and cleanup configuration supported targeted file removal. The original deleted content was not established.
- Encryption/concealment and cleanup software were observed, but use alone did not prove intent.

Compared alternative explanations including shared account access, legitimate privacy activity and automatic application behavior.

## Earlier phases

- [Disk and browser artifacts](../windows-disk-browser-forensics/)
- [Registry and user activity](../windows-registry-forensics/)
- [Memory analysis](../windows-memory-forensics/)

## Evidence to accompany this write-up

- Original anonymized artifact-correlation diagram.
- Evidence matrix with source, finding, confidence and limitation.
- Sanitized NTFS file-event sequence or process correlation.
- Integrity comparison summary without distributing evidence.

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

The original evidence images were not available for independent re-examination during report compilation. The deleted document, original attachment and possible encrypted container were not fully recovered. Neither criminal intent nor legal identity was established.

## What I learned

A good forensic report makes observations traceable, evaluates alternative hypotheses, communicates confidence and acknowledges what the data cannot settle.

