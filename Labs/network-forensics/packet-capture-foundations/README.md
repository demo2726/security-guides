# Packet Capture and Network Forensics Foundations

**Context:** IA473 · Fall 2026 · Authorized academic/training environment

Practiced packet capture, traffic inspection and protocol analysis in a controlled virtual environment. Earlier course records describe tcpdump, Wireshark, TCPFlow, traffic extraction, denial-of-service and wireless incident analysis exercises. Individual output for every exercise is not available.

## Investigation workflow

1. Define the permitted interface, scope, time interval and collection objective.
2. Preserve the original PCAP; record file metadata and calculate a SHA-256 digest.
3. Examine protocol distribution, endpoint and conversation statistics.
4. Narrow analysis to relevant traffic using display filters rather than altering the evidence.
5. Reconstruct selected flows offline where authorized, and treat unknown payloads as untrusted.
6. Record frame references, time basis, findings and limitations.

## Practical validation

See [collection and analysis checklist](documentation/capture-checklist.md) for an evidence-preserving workflow to use on an independently authorized capture. It is newly written, not an original command transcript.

## Related work

- [ARP analysis](../arp-traffic-analysis/) demonstrates protocol counts and endpoint-field interpretation.
- [Emotet case study](../emotet-network-analysis/) demonstrates malware-related network behavior without executing malware.
- [Network incident capstone](../network-incident-capstone/) demonstrates multi-source evidence correlation and reporting.

## Limitations

No new capture was performed for this portfolio. The full introductory assignments were not recovered. Do not treat the workflow or checklist as proof that every exercise was completed or passed.
