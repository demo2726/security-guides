# Windows Disk and Browser Artifact Investigation

**Context:** IA428 Project 1 · Fall 2026 · Authorized academic/training environment  
**Scope:** Completed academic forensic examination

Examined a 21-segment Windows forensic image using Autopsy to identify meaningful account activity, browser artifacts, file evidence and Windows logons. This is phase one of a four-part investigation.

## Tools and skills

Autopsy, NTFS, Windows Event Logs, Browser history, File recovery, Evidence documentation

## Examination workflow

1. Loaded the segmented forensic image and reviewed partitions and user profiles.
2. Examined Windows Security.evtx records, browser searches and downloads.
3. Reviewed recovered documents, images and application traces.
4. Organized the findings chronologically and tied conclusions to paths and event artifacts.

## Results

Five successful interactive-logon records supported one principal local Windows account. Relevant browser and file records supported activity over several days, including downloads of encryption-related software and location research. A locally stored communication draft appeared relevant to the case; later phases tested that interpretation.

Account attribution was strong, but the person physically operating the computer could not be determined.

## Evidence to accompany this write-up

- Redacted Autopsy partition/file tree.
- Interactive logon Event ID 4624 evidence with account details masked.
- Anonymized browser history timeline and artifact citation.

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

Browser history is not proof that activity was performed by a particular person. A draft alone does not prove transmission, and proposed travel is not proof of travel. No private messages, personal images or case identities are included here.

## What I learned

Use multiple artifact types to support a timeline and keep a clear boundary between technical observations and real-world allegations.

