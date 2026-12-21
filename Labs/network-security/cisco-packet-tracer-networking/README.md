# Cisco Packet Tracer — Networking and Switch Security Labs

**Context:** IT150 Networking I · Fall 2026 · Authorized academic/training environment  
**Scope:** Course labs and practical exercises; not a single fully verified enterprise build

Practiced Cisco IOS device configuration, addressing, switched networking, routing and network-protection controls across graded Packet Tracer labs and final practice.

## Tools and skills

Cisco Packet Tracer, Cisco IOS, IPv4/IPv6, VLANs, Trunking, DHCPv4, Routing, Port security, PortFast, BPDU Guard

## Lab topics

| Area | Work practiced |
| --- | --- |
| Addressing | IPv4 subnetting, IPv6 addressing and connectivity |
| Device configuration | Router/switch settings and basic secure management |
| Switching | VLAN creation, access ports, trunk negotiation and troubleshooting |
| Routing | IPv4/IPv6 static, default and floating-route practice |
| DHCP | Address assignment and exclusion configuration |
| Switch security | MAC limits, static/sticky MAC learning, PortFast and BPDU Guard practice |

Semester records show multiple submitted labs, including IPv6, basic device/switching, VLANs, DHCPv4, and graded Packet Tracer midterm parts. VLAN/trunk work included troubleshooting and incomplete assessment items, rather than a flawless implementation.

## Verification approach

Compare running configuration against the intended topology, inspect VLAN and trunk state, verify addressing and routes, test allowed connectivity, and use the relevant switchport/port-security inspection commands. During port-security practice, a duplicate-MAC error illustrated the need to inspect existing learned and configured MAC addresses before adding a static entry.

## Evidence to accompany this write-up

- Original topology and IP plan, using a reconstructed lab if course files cannot be distributed.
- VLAN/trunk verification and route-table output.
- DHCP lease or end-host connectivity test.
- Port security, PortFast and BPDU Guard verification on your own lab.

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

Not every exercise had independently available completion evidence; no claim is made that every final assessment item passed. The original assessment .pka templates and embedded answer checks remain private.

## What I learned

Verify the state of the switch or router, rather than assuming configuration commands succeeded.

