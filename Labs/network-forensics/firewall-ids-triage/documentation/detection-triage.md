# Behavioral detection triage reference

General defensive follow-up ideas derived from the coursework themes. These are not original assignment rules, payload signatures, thresholds or validated detections.

| Behavior | Initial question | Common benign explanation | Further evidence |
| --- | --- | --- | --- |
| Legacy inbound service attempts | Was the exposure expected? | Approved administration or obsolete monitoring | Rule policy, server logs, service inventory |
| Unusual outbound time-sync traffic | Does the destination and schedule match policy? | Normal synchronization or client retry | Approved time-source list, endpoint service state |
| Repeated TCP connection initiation | Is the rate and destination pattern unusual for the asset? | Health checks, service discovery or retries | Baseline and response records |
| Atypical HTTP client | Does the software and request context match expected activity? | Legitimate automation or package retrieval | Process telemetry, application owner and proxy logs |
| Large outbound transfer | Is the volume expected for the business process? | Backup, upload or synchronization | Authorized data-flow baseline, proxy and endpoint evidence |
| Legacy SMB behavior | Is the protocol version and traffic direction approved? | Legacy application requirement | Asset inventory, authentication logs and share access |

A candidate detection should describe expected behavior, required fields, confidence, exclusions and test conditions. Tune and test on approved datasets before operational use.
