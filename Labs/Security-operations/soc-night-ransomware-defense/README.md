# SOC Night — Ransomware Defense Exercise

**Context:** Extracurricular SOC Night · Fall 2026 · Authorized academic/training environment  
**Scope:** Participated in authorized defensive exercise; individual contribution only

Worked in a time-limited simulated ransomware-defense exercise with Windows and Linux targets. Investigated defensive alerts and focused on evidence preservation, unauthorized access controls and remediation.

## Tools and skills

Wazuh, Linux administration, SSH access control, File integrity monitoring, Incident response, MITRE ATT&CK

## Defensive actions

- Reviewed the threat scenario and the available monitoring and system access.
- Investigated suspicious SSH authorized-key changes using Wazuh file-integrity alerts.
- Preserved relevant file and configuration evidence before modifying access.
- Removed an unauthorized-key entry from a training service account, restricted access and documented the remediation.
- Reviewed Windows Defender and privileged-account-change indicators as part of the exercise scenario.

## Lessons for response

Prioritize evidence preservation, validate unauthorized access against baseline, make scoped containment changes and confirm remediation. Maintain access for authorized administrators and coordinate changes with teammates.

## Evidence to accompany this write-up

- Redacted Wazuh file-integrity alert showing the changed file category.
- A before/after access-control validation with usernames and paths minimized.
- Sanitized incident action log describing your role only.

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

This was a training exercise rather than a real ransomware incident. Team-wide outcome, scores and successful Windows remediation were not verified. No credentials, VPN details, targets or live access instructions are included.

## What I learned

Under time pressure, preserve evidence and contain narrowly; do not confuse a threat scenario with an observed host event.

