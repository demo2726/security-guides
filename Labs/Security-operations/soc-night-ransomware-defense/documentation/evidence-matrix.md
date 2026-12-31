# Evidence and conclusion matrix

| Question | Evidence | Conclusion | Limitation |
| --- | --- | --- | --- |
| Was known-good web content restored? | S2: equal SHA-256 outputs for backup and restored file; local HTTP test | Confirmed for sampled page | Initial access and remote service reachability not tested |
| Was original altered content preserved? | S2: copy into restricted evidence directory | Copy recorded | Separate digest of defaced copy not present in reviewed transcript |
| Did FIM detect a key change? | S1: same file added and modified at level 10 | Two records observed | Not proof of two attacks or attribution |
| Was the file retained before removal? | S3: 89-byte file, fingerprint, evidence copy and SHA-256 output | Preservation actions documented | Not independently rehashed today |
| Was potentially unauthorized key access reduced? | S3: zero-length active key file and effective SSH deny entry | Scoped configuration change verified | End-to-end login rejection and persistence unverified |
| Was the service account fully hardened? | S3: password changed; later permission and sudo listing | Partial response | Later 0664 permissions and privileged-group membership need correction/validation |
| Was Windows protection active? | S4: status and exclusions | Enabled protection and no entries in queried exclusions at that time | Tamper protection false; no full endpoint assurance |
| Was ransomware prevented? | No final scoring or encryption validation supplied | Undetermined | No prevention or team-wide outcome claim |

## Confidence discipline

Use "observed" for direct output, "consistent with" for interpretation and "not verified" for missing tests. A successful password login and suspicious authorized-key file do not alone establish attacker identity or successful key-based access. A Defender 5007 change event can reflect normal configuration activity; correlate it with specific changed settings and the authorized baseline.
