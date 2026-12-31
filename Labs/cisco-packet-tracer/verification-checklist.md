# Packet Tracer validation and screenshot checklist

Use this checklist on a self-authored or instructor-approved copy of the lab. Record expected and actual results separately. These are planned validation steps, not historical findings.

| Area | Show on screen | What to explain |
| --- | --- | --- |
| Addressing | Topology, interface addresses and endpoint configuration | How the address and prefix relate to the subnet and gateway |
| Switching | Interface status and MAC table | How frames are forwarded at Layer 2 |
| VLANs and trunks | VLAN membership and trunk state | Why the VLAN boundaries and permitted trunks matter |
| Inter-VLAN | Gateway/routing interface state and connectivity | How routing changes communication between VLANs |
| DHCP | Pool, binding, and end-host configuration | Why exclusions and options are important |
| Switch security | Port-security and spanning-tree state | How edge-port settings reduce unauthorized access and topology disruption |
| Wireless | Client association and wireless network settings | What security and connectivity were validated |
| Dual-stack routes | Routing tables and controlled connectivity tests | Where IPv4/IPv6 traffic is sent; backup route behavior if demonstrated |

## Suggested filenames

In the relevant lab folder, create `screenshots/` and use:

- `01-network-topology.png`
- `02-configuration-verification.png`
- `03-connectivity-or-security-test.png`
- `04-troubleshooting-result.png` (only if there is a documented troubleshooting example)

Keep the originals privately. Capture only genuine evidence from a permitted lab; hide student identifiers, passwords, keys, unrelated tabs and assessment/grade panels.

## Reusable test record

| Test | Expected result | Actual result | Status | Exhibit |
| --- | --- | --- | --- | --- |
| [Describe test] | [Expected] | [Observed] | Pass / Fail / Not tested | [Filename] |

If a test fails, document it honestly. Do not label the topology secure or fully verified unless the scoped checks actually demonstrate that.
