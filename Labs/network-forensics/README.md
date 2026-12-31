# IA473 — Network Forensics and Analysis Portfolio

**Context:** Fall 2026 · Authorized academic/training environment

This collection presents the network-analysis skills I practiced, with supporting evidence summarized from saved course reports. The capstone applies those skills to a simulated incident. The supporting labs use separate evidence sets unless explicitly linked.

| Investigation | Primary skills | Evidence |
| --- | --- | --- |
| [Packet capture foundations](packet-capture-foundations/) | Capture scope, traffic inspection, flow reconstruction | Retrospective workflow; example verification checklist |
| [ARP traffic analysis](arp-traffic-analysis/) | Ethernet, ARP, protocol and endpoint statistics | Report-derived metrics and count visualization |
| [Emotet traffic investigation](emotet-network-analysis/) | Network malware forensics, HTTP, connection and mail traffic correlation | Report-derived metrics and evidence matrix |
| [Firewall and IDS triage](firewall-ids-triage/) | Firewall counts, packet correlation, detection triage | Report-derived policy counts, visual and offline analysis utility |
| [Zeek and firewall timeline](zeek-firewall-timeline/) | UTC normalization, DNS and TLS correlation | Ten grouped timeline events and time-conversion utility |
| [Network incident capstone](network-incident-capstone/) | Multi-source incident analysis, reporting and recommendations | Separate executive summary, incident timeline and sanitized exhibits |

## Evidence standards

- The metrics and timeline in the supporting labs are retrospective extracts from written reports, not fresh examination of original PCAPs.
- Derived figures visualize recorded aggregate results. They are not original Wireshark or Zeek screenshots.
- Evidence sources, uncertainty and limitations are documented in each lab.
- The new utilities are optional offline reproducibility examples; they were not part of the original course investigations.
- Raw captures, instructor templates, challenge answers, malicious binaries, live indicators, unredacted logs and personal or business identifiers are withheld.

The earlier Zeek portfolio summary used a different event total. This edition follows the saved final report's ten grouped timeline rows and explicitly distinguishes that count from source log counts. Confirm course and dataset sharing permissions before publishing.
