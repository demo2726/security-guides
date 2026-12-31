# Emotet observations and confidence boundaries

| Observation | Report basis | Supported conclusion | Not established |
| --- | --- | --- | --- |
| Capture SHA-256 matched display | File-properties and command output comparison | Historical digest comparison documented | New hash verification |
| HTTP file-related request | Report frame 14 | HTTP request observed | Execution or initial infection mechanism |
| Object listing | Report frame 781 reference | HTTP object identified in listing | Successful execution or contents verified here |
| 16 reference-listed C2 addresses | Endpoint/indicator comparison | Historical dataset indicator match | Current address reputation, operator identity |
| 93 mail-filtered IPv4 addresses, minus one workstation | Filtered endpoint listing | 92 external destinations | 92 delivered emails, credentials stolen, or each destination malicious |

The package summarizes observations already documented, without distributing the original object, URLs, addresses, or malicious artifacts. Treat recovered objects as untrusted and preserve them only within authorized evidence handling.
