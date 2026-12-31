# MogakaLab architecture

[Return to project](../README.md)

## Implemented network
![Implemented network topology](implemented-network-topology.png)

Two routed internal subnets, one active DC, two Ubuntu systems and a Windows test client. WAN details withheld. The diagram describes roles and connectivity, not a claim that all inter-segment rules were hardened.

## Original design (proposed)
![Proposed six-zone design](proposed-six-zone-design.png)

Design-example subnets only. These six zones were not deployed as separate networks.

## Certificate authority hierarchy
![PKI chain](certificate-authority-hierarchy.png)

One root and two direct subordinate authorities. The earlier course report documented manual computer enrollment; the later video verifies an intermediate chain, not global endpoint enrollment.

## Centralized logging
![Logging flow](centralized-logging-flow.png)

Three sources deliver events to a dedicated Splunk Enterprise instance. The recent-marker search validates two benign events. UDP syslog is unencrypted; encrypted delivery is future work.

The corresponding Graphviz DOT files are included for editing and regenerating the diagrams.
