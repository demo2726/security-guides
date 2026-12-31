# Evidence and confidence matrix

The report and presentation describe a simulated incident. This is a sanitized transcription of their evidence references, not a new analysis of the original PCAP.

| Claim | Evidence | Assessment |
| --- | --- | --- |
| Original evidence remained unchanged relative to references | SHA-256 matches at intake and final check for all four files | Observed in report; no new rehash performed here |
| Suspicious HTTP delivery | Frame 672 GET, frame 680 HTTP 200 and 9,216 bytes; matching firewall flow | Transfer observed; execution not known |
| Possible C2 | Repeated TCP 2222 flows, including same external destination contacted by both A and B | Reasoned inference; legitimate alternate-port traffic possible |
| Suspected internal movement | Frames 4912-4942: administrative shares, write and service-control interaction | Observed traffic; successful deployment / execution not established |
| RDP activity | Frames 6614-6616; frame 6616 shows CredSSP selection | Negotiation observed; successful interactive login not proven |
| External SMB scanning | 240 attempts, 205 destinations, 480 SYN packets including retransmissions; firewall 240 drops / 0 allows | High confidence observed scanning/blocking; no proof of external infection |
| Business file access | Frames 7625, 7637, 7649 | Reads observed; unauthorized collection not established |
| Outbound transfer | Frame 11353 HTTP POST and 11355 HTTP 200; correlated firewall flow; exact binary match of ZIP within HTTP body | Transfer confirmed; purpose, authorization and recipient retention unknown |
| Malware attribution | Recovered MZ artifact signatures and historical reputation records | Malware family and execution not determined; no artifact executed |

## Evidence preservation and time

The four supplied evidence types were packet capture, firewall logs, DHCP leases and staff directory. All four matched reference SHA-256 hashes at intake and final verification. Original hashes and source files are withheld. Packet and firewall times were correlated in UTC. DHCP local EST times required a five-hour offset; the capture-properties screenshot shows local time with the same elapsed duration. Individual packet event timestamps have greater precision than firewall timestamps.

## Behavior mapping (as documented in the course report)

The original analysis used ATT&CK IDs T1105 (transfer), T1046 (discovery), T1021.002 (SMB/admin shares), T1021.001 (RDP), T1039 (shared-drive reads), and T1048.003 (unencrypted outbound transfer). These mappings are historical analytical hypotheses, not a fresh validation against the current version of ATT&CK or proof of attacker intent.

## Outbound request versus archive

HTTP request body: 2,302,038 bytes. Embedded ZIP: 2,301,857 bytes. The difference of 181 bytes reflects surrounding multipart material, not additional recovered business data. Firewall bytes sent are a transport measure and should not be equated with archive size. The four uncompressed member sizes are shown in the [archive composition CSV](../evidence/archive-composition.csv).

The two business-named members total 1,292 bytes; 2,300,000 bytes were padding. File sensitivity and transfer authorization were not established. The original business-file contents, account names, personal assignments and raw payloads are intentionally excluded.

## Remaining uncertainties

Endpoint process, service, authentication and disk/memory evidence would be needed to establish execution, persistence, successful interactive access and causation. Directory records indicate expected assignments, not identities of actual human operators. No real person should be attributed to the activity based on this simulated evidence.
