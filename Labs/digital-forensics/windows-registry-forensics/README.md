# Windows Registry and User Activity Investigation

**Context:** IA428 Project 2 · Fall 2026 · Authorized academic case

I used Registry artifacts to establish operating system and account context, investigate application activity and corroborate earlier disk-based observations.

[IA428 portfolio index](../IA428-portfolio-index.md) · [Comparison counts](evidence/integrity-comparison.csv) · [Sanitized application chronology](evidence/application-activity.csv) · [Artifact interpretation matrix](documentation/artifact-matrix.md)

## Verified saved-record comparisons

| Record comparison | Matching / total |
| --- | ---: |
| Project 2 image segment MD5 values | 21 / 21 |
| Project 2 exported Registry hive MD5 values | 6 / 6 |

Rechecked the comparison CSVs from the later Project 4 evidence archive. The Project 2 report contains older narrative gaps about missing beginning/end records; the saved comparison tables were available for the later recheck. This establishes equality of stored digest values, not new hash calculation on original files.

## Operating system and account context

The Registry report identified Windows 10 Pro, release 1809, build 17763.1. SAM and ProfileList records associated a local account with its profile and SID. UserAssist, BAM and other artifacts were used to correlate application activity with that account.

## Artifact interpretation

| Artifact | Analytical contribution |
| --- | --- |
| SAM / ProfileList | Account and profile association |
| UserAssist | Shell-associated application activity |
| BAM | SID-associated executable activity and timestamps |
| Uninstall keys | Installation/configuration evidence |
| Run keys | Startup configuration, not proof of successful launch |
| RecentDocs / shortcuts | File-reference activity; not proof of content or intent |

The recorded application chronology supports evidence of installation and activity for encryption and cleanup software, along with separate image-tool activity. TrueCrypt and CCleaner activity was corroborated by multiple Registry artifacts. The source does not prove that a particular file was encrypted, cleaned, or concealed. Some artifact records have different semantics, including key LastWrite versus value-data timestamps.

Source: final Project 2 Registry appendix and later comparison CSVs. Paths, account names, SIDs, digests, case-specific files and sensitive content are excluded. No original hive was rehashed or re-parsed for this portfolio.

## What I learned

Link accounts to activity with independent artifacts, and distinguish configuration, launch evidence, and the actual effect of a program.
