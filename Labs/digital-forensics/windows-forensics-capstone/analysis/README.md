# Recount and integrity-record validation

The [Python helper](recount_exported_evidence.py) was newly authored with assistance for this portfolio. It is not presented as an original class submission or a Volatility plugin. It uses the Python standard library and reads the private Project 4 submission ZIP without extracting or executing its contents.

Run locally only with authorized access to your own archive:

```bash
python3 analysis/recount_exported_evidence.py /path/to/private-submission.zip
```

Optionally pass your authorized expected memory MD5 with `--expected-memory-md5` to compare both recorded memory digests against that reference. No raw identifiers or digest values are printed. With no reference the reference comparison is null, not assumed true.

The [verified output](../evidence/verified-output-summary.json) was generated against the saved private submission archive and the expected memory digest recorded in the submitted report. The helper normalizes tree indentation before parsing PIDs, counts unique PID values and compares stored MD5 records. It does not calculate hashes of original disk or memory image bytes, verify chain of custody, establish malicious processes or independently reproduce the original examination.
