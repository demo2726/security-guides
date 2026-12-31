# Windows Disk and Browser Artifact Investigation

**Context:** IA428 Project 1 · Fall 2026 · Authorized academic case

I examined a segmented Windows forensic image using Autopsy. I correlated successful interactive logons with user profile information, browser history and downloads, and recovered filesystem artifacts. These findings formed the starting hypotheses for the Registry and memory phases.

[IA428 portfolio index](../IA428-portfolio-index.md) · [Recorded metrics](evidence/observed-metrics.csv) · [Evidence matrix](documentation/evidence-matrix.md)

## Recorded findings

| Metric | Result |
| --- | --- |
| Image segments | 21 |
| Successful interactive logon records reviewed | 5 (Windows Security Event ID 4624, type 2) |
| Account association | Same principal local account in the five records |
| Recorded complete-image MD5 comparison | First documented and later values reported matching |

The authentication records supported attribution to an account, not identification of the person operating the computer. Browser history, searches and downloads provided activity context. A local communication draft provided a hypothesis that later projects evaluated, but a draft did not prove transmission or human authorship.

## Examination approach

- Load the authorized image and inspect partitions and profiles.
- Review Security event records and correlate the account with filesystem artifacts.
- Examine browser records, downloads and relevant file metadata.
- Document timestamps and precise private artifact references.
- Separate observations from interpretations, and revisit unresolved evidence in later phases.

## Integrity limitations

The Project 1 report records matching complete-image MD5 values over the concatenated 21 segments. It explicitly warns that the first documented hash's true pre-examination timing must be checked against original command output. Do not treat a later-reconstructed comparison as proof of pre-analysis chain of custody. No image was rehashed for this package. Project 2's later comparison uses per-segment records, a distinct scope.

## Further work

The [Registry investigation](../windows-registry-forensics/) examines account and program-activity artifacts; the [memory investigation](../windows-memory-forensics/) examines runtime state. The [capstone](../windows-forensics-capstone/) re-evaluates the cross-source conclusions.

Source: saved revised-final IA428 Project 1 report (findings, evidence integrity appendix, and recorded examination workflow). Raw personal messages, browser queries, files, identities and case details are withheld. No real-world identity or intent is established.
