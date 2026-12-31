# Module 12: IPv4/IPv6 static and default routes

[Return to Packet Tracer lab index](../README.md)

**Context:** IT 150, Fall 2026 · Authorized coursework simulation  
**Focus:** Static, default and floating routing

## Objective

Practice inspecting and configuring static/default routes in a dual-stack lab.

## Course evidence

Submitted lab received full credit in the class record. Saved routing discussion shows IPv4/IPv6 route practice and a correction to IPv6 address syntax; no new connectivity tests were performed. The original activity file is retained in the private class archive; this write-up does not reproduce assessment instructions or answer keys.

## Concepts to explain

- Distinguish a network route, host route and default route.
- Explain the use of administrative distance for a backup route.
- Compare the intended next hop or exit interface with actual route-table state.


## Validation approach

These are suggested inspection steps for an independently authorized demonstration. Outputs depend on the topology, device model and supported command set. Do not describe a result as verified unless it was observed.

- `show ip route`
- `show ipv6 route`
- `show running-config | include route`
- `traceroute <authorized destination>`


## Evidence to add

- [ ] Dual-stack network topology
- [ ] IPv4 and IPv6 routing tables; primary and backup path verification if tested

- [ ] Document any unsuccessful checks, changes made, and the final test result.

Use original screenshots of your own permitted lab; do not publish course solution templates, assessment keys, credentials or unapproved material. No original screenshot is supplied in this documentation package.

## Troubleshooting reflection

A static IPv6 route attempt required correction of an address's colon placement. Read the full address and prefix, validate syntax, then check the actual routing table and reachability rather than trusting configuration input alone. A configured route does not establish successful forwarding.
