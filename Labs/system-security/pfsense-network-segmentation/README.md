# pfSense Network Design and Segmentation

**Context:** IA462 · Fall 2026 · Authorized academic/training environment  
**Scope:** Design plus two-segment lab deployment

Developed a virtual firewall architecture for a segmented enterprise-style training network. Compared firewall platforms, selected pfSense, designed role-based zones and validated connectivity in the smaller deployed lab.

## Tools and skills

pfSense, Proxmox VE, IPv4 subnetting, Routing, Firewall rules, DHCP, Network segmentation

## Design decisions

| Proposed zone | Example design subnet | Purpose |
| --- | --- | --- |
| Management | 10.10.10.0/24 | Privileged administration |
| Windows | 10.10.20.0/24 | Windows clients |
| Linux | 10.10.30.0/24 | Linux utilities |
| Servers | 10.10.40.0/24 | Directory, DNS, PKI |
| SOC/logging | 10.10.50.0/24 | Central monitoring |
| DMZ | 10.10.60.0/24 | Isolated exposed services |

The addresses above are design examples. The actual course lab used two internal /24 networks connected through pfSense. I selected pfSense for its virtual deployment, accessibility and ability to teach transferable networking and policy concepts.

## Implementation and troubleshooting

1. Attached virtual interfaces to the intended virtual bridges and assigned the Windows and Linux networks.
2. Tested gateway, addressing, routes and name resolution from guest systems.
3. Diagnosed a Linux segment problem: the gateway had an ARP entry but traffic was not passing.
4. Identified an interface rule issue on pfSense, applied a lab-appropriate rule and verified restored connectivity.

The exercise showed why assigning an interface address does not automatically authorize routed traffic.

## Evidence to accompany this write-up

- Actual pfSense interface overview with uplink details redacted.
- Sanitized firewall policy view.
- Before/after gateway, DNS and connectivity tests.

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

The six-zone architecture was a proposal, not a fully implemented deployment. Lab-wide broad permission rules were not a final production least-privilege policy.

## What I learned

Separate connectivity, DNS and filtering checks before changing rules; segment by role and trust rather than operating system alone.

