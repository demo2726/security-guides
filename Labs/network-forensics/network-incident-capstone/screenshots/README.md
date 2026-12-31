# Selected evidence excerpts

These five screenshots are authentic excerpts from the updated IA473 report and its evidence appendix, not recreated Wireshark interfaces. They are cropped or masked to remove paths, case identifiers, addresses, hashes and file-specific URLs. The original report is marked confidential: the excerpts remain a publication-review draft until sharing is approved.

| Screenshot | Original evidence | Interpretation |
| --- | --- | --- |
| [Capture properties](01-capture-properties.png) | Figure 3 | PCAP format and elapsed duration; displayed local EST, not UTC |
| [Final evidence check](02-final-evidence-check.png) | Final verification appendix | All four original files reported OK |
| [HTTP request details](03-http-request-details.png) | Figure 6; frame 672 | GET request and response reference 680; method observed, execution not established |
| [RDP negotiation](04-rdp-negotiation.png) | Figure 9; frame 6616 | CredSSP selected; successful desktop login not demonstrated |
| [SMB conversations](05-filtered-smb-conversations.png) | Figure 12 | 240 TCP conversations and 205 IPv4 pairs; original IP columns masked; firewall correlation in report establishes 240 drops |

![Capture properties](01-capture-properties.png)

![Integrity check](02-final-evidence-check.png)

![HTTP protocol details](03-http-request-details.png)

![RDP protocol negotiation](04-rdp-negotiation.png)

![Filtered conversations](05-filtered-smb-conversations.png)

The original customer-named files, raw captures, directory data and recovered files were not included. The excerpts are not full standalone proof of every finding; the private academic report retains the original context.
