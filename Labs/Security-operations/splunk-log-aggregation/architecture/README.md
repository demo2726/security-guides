# Implemented logging architecture

![Centralized logging and validation](log-aggregation-flow.png)

The diagram is shared with MogakaLab and represents the implemented collection architecture: the Windows and Linux Universal Forwarders send to Splunk via TCP 9997, while pfSense sends remote syslog via UDP 5514. All three feed the main index. The inventory checks and controlled endpoint markers are search validation, not an automated alerting pipeline.

The [Graphviz source](log-aggregation-flow.dot) is included for editable documentation.
