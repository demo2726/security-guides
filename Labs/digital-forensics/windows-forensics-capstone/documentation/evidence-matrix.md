# Evidence and confidence matrix

| Finding | Source | Support and limitations |
| --- | --- | --- |
| System baseline | Registry system/version records and Volatility info | Windows build and capture-time context; no hardware-owner inference |
| Account attribution | SAM, ProfileList, Security.evtx, memory process/session records | Strong support for principal account and active session, not physical identity |
| Configured online identity | Application profile cache and memory account metadata | Corroborates configured identity; display names are not legal identity |
| Message state | Local disk draft and structured memory message record | Beyond draft-only evidence; receipt, readership and human authorship not established |
| Program activity | UserAssist, BAM, Prefetch, loaded driver and process references | Historical use and active software; no proof of a specific encryption or image hiding operation |
| Targeted file removal | NTFS USN sequence and memory corroboration; cleanup configuration | Stronger than ordinary deletion; exact original content, executing process and intent unknown |
| Candidate attachment recovery | Candidate dimensions, carving results and PNG validation | Seven incomplete candidates, zero complete; partial derived image not verified as original |
| Process enumeration | pslist, psscan and pstree exports | Differences in coverage; two scan-only PIDs with exit records, not evidence of hiding |
| Evidence integrity | Stored P2 and P4 MD5 records | Matched available records; P4 start-disk record absent; original images not rehashed |

## Earlier phases and revision

Project 1 examined disk/browser and file evidence. Project 2 established system and account baseline through Registry and activity records. Project 3 added memory process/session evidence and volatile application context. Project 4 combined those sources and additional exports, narrowing uncertainty about draft-only message status and file deletion. Results are graded by corroboration and credible alternatives; a trace that can arise automatically is not treated as direct evidence of manual action.

## Alternative explanations

Consider shared-account activity, self-selected display names, automatic application behavior, legitimate use of privacy tools and potential acquisition-related activity. Distinguish filesystem metadata, event timestamps and Registry LastWrite times. The snapshot boundary prevents interpreting post-capture disk events as events present in the earlier memory.

## Evidence quality

The [UTC timeline](../evidence/artifact-timeline.csv) summarizes selected documented milestones without identifying the original people, case or data. A [new read-only record-check helper](../analysis/README.md) rechecked the supplied exported records for this portfolio, but the original examination was not repeated. The exported archive and full original reports remain private.
