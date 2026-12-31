# SOC Night — Ransomware Defense Exercise

**Context:** Fall 2026 extracurricular SOC Night, December 16–17 · Authorized simulated enterprise environment  
**Role:** Individual defender on a team; the results below describe my recorded actions, not the team's overall performance.

I investigated a simulated web defacement and suspicious service-account SSH activity, preserved evidence before remediation, restored known-good web content, and reviewed Windows security telemetry. The exercise emphasized maintaining service availability while reducing unauthorized access.

[Executive summary (PDF)](report/soc-night-case-summary.pdf) · [Incident action log (CSV)](evidence/action-log.csv) · [Evidence matrix](documentation/evidence-matrix.md) · [Validation checklist](documentation/validation-checklist.md)

## Key results

| Evidence | Recorded result |
| --- | --- |
| Web restoration on Linux host A | Restored a 215-byte known-good homepage; restored file and backup SHA-256 matched |
| Website service | Local HTTP request returned the restored page |
| Wazuh file integrity monitoring | Two records for the same SSH key file: added and modified (level 10) |
| SSH key investigation on Linux host B | 89-byte original file preserved and SHA-256 recorded; active file reduced to 0 bytes |
| Service-account access | SSH deny rule visible in effective configuration; password rotation reported successful |
| Windows endpoint review | Antivirus, real-time and behavior monitoring reported enabled; queried exclusions empty; tamper protection reported disabled |

Two FIM entries are records for one file, not two independent compromises. Hashes were compared or recorded during the exercise; the original files were not rehashed for this portfolio.

## Response workflow

![Response workflow, a derived diagram rather than an original network topology](architecture/response-workflow.png)

## Investigation and actions

### 1. Web service recovery

I inspected the web service configuration and the unexpected homepage, identified a pre-incident backup, copied the defaced page into a restricted evidence directory, and restored the known-good file. I compared SHA-256 digests of the restored page and backup, then used a local HTTP request to verify that the expected page was served. This verified the recovered content locally; it did not demonstrate eradication of the underlying access vector or external service availability.

### 2. Suspicious SSH key and service-account containment

The Wazuh dashboard showed file-integrity events for a service-account key file. Host records showed an 89-byte key file and a successful password-authentication session. I recorded its fingerprint, copied the file into a restricted evidence directory, recorded the copy's SHA-256, and emptied the active file. I checked active processes and sessions, configured a scoped SSH deny rule, verified the effective configuration after reload and rotated the account password.

The service account was still in the privileged group in the available listing. File permissions were initially observed as 0600 after truncation but a later listing showed 0664. Final permission hardening, privilege removal and a failed-login test were therefore **not verified**. The source records support a suspicious access hypothesis, not proof of attacker identity or of a successful key-based login.

### 3. Windows security checks

I reviewed Defender status, configured exclusions and recent event 5007 configuration changes. The sampled system reported active protection, no entries in the three queried exclusion fields and disabled tamper protection. Configuration changes require context; event 5007 alone is not proof of malware. I also queried privileged-group membership. No Windows remediation or prevention of encryption is claimed.

## Tools and skills

Wazuh FIM, Linux administration, SSH configuration, file permissions, SHA-256, Nginx, HTTP service validation, PowerShell, Windows Defender telemetry, incident triage and reporting.

## What I learned

- Preserve evidence before making containment changes.
- Correlate monitoring alerts with host records instead of treating severity as proof.
- Verify both restored service content and the effectiveness of access restrictions.
- Recheck final permissions and privileges; an earlier successful change may not persist.
- Separate observed activity, plausible interpretation and unverified outcomes.

## Scope and supporting evidence

This public-facing draft uses role labels in place of actual hosts and accounts. The [source-derived action log](evidence/action-log.csv), [evidence matrix](documentation/evidence-matrix.md) and [summary exhibits](evidence/README.md) are based on saved terminal and dashboard text, not reconstructed attack artifacts. The diagram is newly created. No raw logs, access details, keys, challenge answers or original screenshots are distributed; see the [screenshot checklist](screenshots/README.md).

The exercise scenario, evidence and findings describe an authorized simulation. No team score, complete containment, eradication, ransomware prevention, or real-world incident outcome is established. Confirm event sharing rules before publication.
