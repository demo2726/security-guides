# Network Incident Investigation - PCAP and Firewall Correlation

**Dickson Mogaka | Eastern Michigan University | IA473 Network Forensics | Fall 2026**  
**Context:** Authorized simulated business-network incident, March 9, 2023 (UTC). This was a course investigation, not a real-world client engagement.

I investigated a simulated network incident using Wireshark, firewall records, DHCP leases and directory assignments. I preserved evidence integrity, reconstructed the chronology, examined suspicious network and file-transfer behavior, and communicated the findings and recommendations in an executive briefing.

[Executive case summary (PDF)](report/network-forensics-executive-summary.pdf) · [Evidence gallery](screenshots/README.md) · [Incident timeline (CSV)](evidence/incident-timeline.csv) · [Evidence and confidence matrix](documentation/evidence-matrix.md) · [Response recommendations](documentation/response-recommendations.md)

## Results at a glance

| Finding | Observed result |
| --- | ---: |
| Original evidence files verified against supplied SHA-256 references | 4 of 4, at intake and final check |
| Capture packet count | 13,580 |
| Capture duration | 2 hours, 44 minutes, 41 seconds |
| Suspicious initial HTTP download | 9,216 bytes |
| External SMB connection attempts from workstation C | 240 to 205 distinct destinations |
| Firewall outcomes for those SMB attempts | 240 drops, 0 allows |
| Outbound HTTP request body containing an intact ZIP | 2,302,038 bytes |
| Recovered ZIP length | 2,301,857 bytes |

The event totals are specific to the supplied simulated evidence. They do not measure real incidents or infected hosts.

## Scope and network relationships

![Observed incident relationships](architecture/network-relationships.png)

The diagram uses role-based labels, masks the original addresses, and shows observed network relationships rather than proof of a single causal attack chain. Three workstations were prioritized for containment and the file server for further investigation.

## Investigation methodology

1. Compared SHA-256 evidence references at intake and again after analysis; all four supplied files matched.
2. Reconciled packet capture and firewall timestamps in UTC and normalized DHCP local time.
3. Reviewed endpoints, DHCP assignments and protocol metadata to assess device roles.
4. Correlated packet frames and firewall entries for HTTP, SMB, DNS, RDP and unusual external traffic.
5. Examined exported HTTP and SMB objects and recorded signatures and hashes without executing recovered artifacts.
6. Verified a ZIP embedded in a multipart HTTP body and distinguished the archive length from HTTP request and firewall byte counts.
7. Recorded observed, inferred and undetermined findings and translated them into containment and hardening recommendations.

**Tools:** Wireshark 4.6.4, grep, SHA-256 verification, Python for offline binary comparison, archive integrity testing and protocol analysis. TShark was installed but file-access issues meant its output was not relied upon.

![Final evidence verification - four OK results](screenshots/02-final-evidence-check.png)

## Incident timeline

| UTC (March 9, 2023) | Observation | Interpretation / limit |
| --- | --- | --- |
| 18:14 | Workstation A downloaded 9,216 bytes over HTTP | Suspicious delivery; execution unknown |
| 18:15 | Repeated external TCP 2222 activity began | Possible command and control; alternate legitimate use possible |
| 18:48 | Workstation A internal ARP/SYN scanning | Discovery observed |
| 19:01 | Administrative SMB share activity and service-control interaction from A to B | Possible lateral movement; successful execution unverified |
| 19:02 | Workstation B contacted same external destination | Correlation, not proof of causation |
| 19:14 | Workstation C unusual DNS activity and blocked HTTP attempt | No successful external connection observed for this attempt |
| 19:16-19:39 | Workstation C external TCP 445 scanning | 240 drops; no captured external SMB response |
| 19:25 | Workstation B RDP negotiation with file server | Transport established; interactive login not proven |
| 19:35 | File server returned business files to workstation B | Reads observed; unauthorized collection remains an inference |
| 20:05 | Outbound multipart HTTP POST from workstation B, followed by HTTP 200 | Archive transfer verified; authorization unknown |

See the [expanded timeline](evidence/incident-timeline.csv) for original frame or firewall entry references. The time standard is UTC; the original capture properties screenshot displayed local EST.

## Key finding 1 - Firewall containment

![Filtered Wireshark conversation counts](screenshots/05-filtered-smb-conversations.png)

Wireshark and the firewall records supported 240 external SMB attempts to 205 distinct destinations. Each attempt had a retransmission in the capture (480 SYN packets). The firewall recorded 240 drops and zero allows for these attempts. No external TCP 445 response was captured. This establishes observed blocking, not successful infection or complete protection against every network threat.

## Key finding 2 - Verified outbound archive

The HTTP POST body was 2,302,038 bytes; an intact 2,301,857-byte ZIP was recovered from it. Archive integrity checks passed all four entries, and independent hash comparisons matched the extracted members. Two business-named files totaled 1,292 bytes; the other entries were a short exercise readme and 2,300,000 bytes of padding. The two business filenames and file contents are withheld. Data sensitivity and authorization remained unresolved.

See [archive composition](evidence/archive-composition.csv). An HTTP 200 status alone would not establish the request body contents or recipient retention.

## Key finding 3 - Confidence and investigation limits

- **Observed:** HTTP delivery and outbound transfer, scanning, SMB and RDP protocol activity, and matching evidence-integrity checks.
- **Inferred:** Possible command and control, lateral movement, collection and unauthorized exfiltration.
- **Not determined:** Malware family, initial execution, persistence, successful RDP authentication, operator identity and transfer authorization.

Historical reputation research was performed as part of the class but is not a current reputation assessment and does not prove malware identity. MITRE ATT&CK was used to categorize behaviors, not to establish attribution. See the [evidence matrix](documentation/evidence-matrix.md).

## Response recommendations

- **Immediate:** Prioritize isolation of the three suspicious workstations, preserve volatile and disk evidence, review account exposure and determine the sensitivity and authorization of the transfer.
- **Near term:** Centralize firewall, authentication and endpoint telemetry; synchronize clocks; validate behavior-based detections and restrict unauthorized egress.
- **Long term:** Improve segmentation, privileged access, patch management, recovery testing and incident response procedures.

See [response recommendations](documentation/response-recommendations.md) for the rationale and tradeoffs.

## Executive communication

[Read the two-page sanitized executive case summary](report/network-forensics-executive-summary.pdf). I also completed a 10-slide academic presentation. The full original report, slides, recording and course evidence are not included in this publication draft.

**Publication scope:** This is a role-anonymized, selected-evidence summary of a simulated case. Original case name, addresses, personnel, account names, file contents and payloads are withheld; screenshot excerpts are cropped and masked. The original report was marked confidential. Confirm institutional sharing permission before posting any derived evidence or case details.
