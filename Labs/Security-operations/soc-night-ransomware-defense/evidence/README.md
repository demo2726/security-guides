# Source-derived evidence

This directory contains a minimized retrospective action log, not original event exports. Source IDs map to original saved exercise records in the author's private archive:

| ID | Source record | Evidence used |
| --- | --- | --- |
| S1 | Wazuh dashboard text, saved December 17 | FIM records displayed December 16 at 19:11:18.306 and .312; same key file, added and modified; level 10 |
| S2 | Linux web-server terminal transcript, saved December 16 | Web service root inspection, preservation of defaced content, restore from backup, two matching SHA-256 output lines, local HTTP verification |
| S3 | Linux service-account terminal transcript, saved December 17 | 89-byte file, copied evidence hash, zero-length live file, effective SSH denial, password change, privilege and permission follow-up |
| S4 | Windows PowerShell transcript, saved December 17 | Defender status, exclusion query, event 5007 review and privileged-group query |

Wazuh display time and Linux UTC differ by five hours for the key creation event. This is consistent with a local-time display offset, but dashboard timezone was not independently established. Keep the original time bases rather than combining them into a claimed precisely normalized timeline.

All sensitive account names, hostnames, IP addresses, fingerprints, raw hashes, exact file paths and original content are withheld. No source transcript is included. The two same-file FIM records should not be counted as two separate incidents.
