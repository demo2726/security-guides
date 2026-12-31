# Module 9: Switch security

[Return to Packet Tracer lab index](../README.md)

**Context:** IT 150, Fall 2026 · Authorized coursework simulation  
**Focus:** Port security, STP protections

## Objective

Practice access-port MAC restrictions, PortFast and BPDU Guard.

## Course evidence

Submitted lab received full credit in the class record. Saved troubleshooting discussion included a rejected duplicate static MAC entry; no new verification run was performed. The original activity file is retained in the private class archive; this write-up does not reproduce assessment instructions or answer keys.

## Concepts to explain

- Inspect existing static and learned MAC addresses before making changes.
- Review the configured MAC limits and violation behavior.
- Use PortFast and BPDU Guard on appropriate edge ports and validate their state.


## Validation approach

These are suggested inspection steps for an independently authorized demonstration. Outputs depend on the topology, device model and supported command set. Do not describe a result as verified unless it was observed.

- `show port-security`
- `show port-security interface <access-port>`
- `show spanning-tree interface <access-port> detail`
- `show mac address-table`


## Evidence to add

- [ ] Switch and endpoint topology
- [ ] Port-security and spanning-tree output; a documented authorized validation test

- [ ] Document any unsuccessful checks, changes made, and the final test result.

Use original screenshots of your own permitted lab; do not publish course solution templates, assessment keys, credentials or unapproved material. No original screenshot is supplied in this documentation package.

## Troubleshooting reflection

The duplicate-MAC error encountered during a static entry attempt illustrates the need to inspect existing MAC associations before changing access-port policy. Review the existing configuration and learned addresses, confirm the intended port and then make a scoped correction in the authorized lab. The saved discussion does not establish which final correction resolved the duplicate.
