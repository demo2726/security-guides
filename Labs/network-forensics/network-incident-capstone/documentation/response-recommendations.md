# Executive response recommendations

These are recommendations for the simulated case, not actions actually carried out against a live organization.

| Priority | Recommended action | Rationale |
| --- | --- | --- |
| Immediate | Prioritize isolation of the three suspicious workstations and preserve disk/memory evidence | Interrupt potential unauthorized activity while retaining investigative evidence |
| Immediate | Review file-server activity and account exposure from trusted systems | Establish execution and authentication facts before attributing activity |
| Immediate | Retain SMB perimeter blocks and investigate unauthorized outbound transfers | The observed firewall blocked the SMB attempt set; other egress still needs analysis |
| Immediate | Evaluate archive sensitivity and transfer authorization with appropriate incident-response personnel | The confirmed outbound archive is distinct from a confirmed disclosure of sensitive data |
| Near term | Centralize endpoint, firewall and identity telemetry and synchronize timestamps | Improve cross-source correlation and avoid false conclusions from missing or misaligned events |
| Near term | Test behavior-based alerts for scanning, unusual egress, administrative share activity and large outbound transfers | Make investigations repeatable; baseline and tune against legitimate operations |
| Long term | Segment workstations and servers, restrict administrative access and enforce least privilege | Reduce exposure to lateral movement |
| Long term | Confirm OS versions and patch status, validate backups and exercise incident response | Improve resilience without assuming support status from partial network fingerprints |

Restrictive network controls can disrupt legitimate workflows. Pilot changes, document exceptions and obtain approval; track business impact and validate controls.
