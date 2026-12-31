# Windows Digital Forensics Capstone - Multi-Artifact Correlation

**Dickson Mogaka | Eastern Michigan University | IA428 Digital Forensics II | Fall 2026**  
**Context:** Authorized academic examination; privacy-preserving portfolio case study, not a real-world client engagement.

I combined disk, Windows Registry, volatile memory, event logs and application artifacts from my four IA428 projects into an evidence-based reconstruction of Windows account activity, communications, software use and file deletion. I documented competing interpretations and the limits of each artifact instead of equating a technical trace with a person's identity or intent.

[Executive case summary (PDF)](report/windows-forensics-summary.pdf) · [Evidence matrix](documentation/evidence-matrix.md) · [UTC timeline](evidence/artifact-timeline.csv) · [Verification results](evidence/verified-output-summary.json) · [Workflow diagram](architecture/README.md) · [Evidence exhibit](screenshots/README.md)

## Verified results

| Observation | Result |
| --- | ---: |
| Project 2 hive start/end MD5 records matched | 6 of 6 |
| Project 2 disk segment start/end MD5 records matched | 21 of 21 |
| Project 4 disk ending MD5 records matched historical Project 2 endings | 21 of 21 |
| Project 4 memory start/end MD5 records matched expected reference | Both matched |
| Project 4 starting disk record | Not available |
| Volatility pslist / psscan / pstree unique PIDs | 135 / 137 / 27 |
| PIDs present in psscan but not pslist | 2, both with recorded exit times |
| Attachment candidate carving | 7 incomplete; 0 complete |

The counts and hash-record comparisons were recomputed from saved text/CSV outputs in the private submission archive. No original disk or memory image was rehashed or reexamined for this portfolio. Matching recorded digests does not substitute for the missing Project 4 disk starting record.

## Multi-artifact methodology

![Forensic correlation workflow](architecture/artifact-correlation.png)

| Evidence source | Contribution |
| --- | --- |
| Disk and Security.evtx | Account logon records, browser and file artifacts |
| Registry hives | System baseline, SAM/ProfileList mapping, BAM and UserAssist activity |
| Volatility 3 | System information, process ownership, loaded modules, application state |
| NTFS metadata | File reference continuity, overwrite/rename/deletion sequence |
| SQLite, LevelDB, shortcuts and Prefetch | Corroboration of application and file activity |

**Tools:** SIFT Workstation, Autopsy, RegRipper, Registry Explorer, Volatility 3 2.27.0, NTFS metadata, SQLite, LevelDB, Windows event logs, hashing and read-only Python parsing.

## Finding 1 - Windows account and session attribution

The examined system was Windows 10 Pro 1809 (build 17763). Registry SAM/ProfileList records established the principal configured account. Disk Security.evtx logon records and memory process creation timestamps supported the same interactive session. The configured application identity was supported by independent application/profile records.

This strongly supports account-level attribution, not identification of the physical user. Account names, personal identifiers, SIDs and communication content are withheld.

## Finding 2 - Memory process enumeration

| Volatility output | Parsed rows | Unique PIDs |
| --- | ---: | ---: |
| pslist | 135 | 135 |
| psscan | 150 | 137 |
| pstree | 27 | 27 |

Two scan-only PIDs had recorded pre-capture exit times. The additional scan results do not prove hidden or malicious processes. The saved pstree output had limited coverage and should not be treated as a full process inventory. See the [recount helper](analysis/README.md) and its actual [aggregate results](evidence/verified-output-summary.json).

![Selected imported windows.info fields from the original exhibit](screenshots/01-windows-info-exhibit.png)

## Finding 3 - Application-state corroboration

Earlier disk examination recovered draft text; the memory examination found corresponding structured application message state. The integrated capstone therefore narrowed a previous draft-only interpretation. A second application's profile data provided configured-identity corroboration. Server-side delivery, recipient reading, legal identity and human authorship remained unproved.

## Finding 4 - File-removal evidence

The same NTFS file reference appeared in overwrite/truncation, rename and deletion artifacts. Memory and disk metadata plus a cleanup configuration supported the interpretation of targeted file removal. The exact executing process, physical user, motive and original file content were not established.

Software-installation and execution artifacts and a loaded encryption driver supported historical software activity, not proof of a mounted container, hidden data or a specific encryption operation.

## Finding 5 - Recovery and negative results

Seven PNG candidates matched expected attachment dimensions; none was fully carved. Original-size candidates failed structure and pixel decoding. One derived partial image was saved, but it is not verified as the original attachment. Empty search results and empty database tables do not prove the corresponding activity never occurred. The attachment, deleted document and possible encrypted container were not fully recovered. See [recovery and integrity limitations](documentation/recovery-and-integrity.md).

## Earlier projects

- [Project 1 - Disk and browser artifacts](../windows-disk-browser-forensics/)
- [Project 2 - Registry and user activity](../windows-registry-forensics/)
- [Project 3 - Memory analysis](../windows-memory-forensics/)
- [SIFT forensic workstation](../sift-forensic-workstation/)

The capstone integrates the earlier phases rather than duplicating their raw evidence.

## Limitations and publication scope

This is a selected-evidence portfolio draft. Original case identities, allegations, addresses, message bodies, recovered media, file contents, raw memory and disk images, registry exports and full reports are intentionally excluded. The full assignment required deeper case-specific conclusions that are not reproduced here. Confirm institutional permission to publish any derived course results.

The key lesson is to preserve and document evidence, compare independent artifacts, distinguish recorded values from interpretation and report what remains unknown. Technical traces do not by themselves establish criminal intent or human identity.
