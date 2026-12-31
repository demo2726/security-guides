# Offline firewall policy counter

New portfolio helper, not an original exercise tool. It counts rows by `policy` and `action` in an authorized CSV export without reading packet contents, modifying firewall rules, or sending any network traffic. Header names are case-insensitive. Rows with blank fields are rejected rather than silently discarded.

Run on a private local export:

```bash
python3 summarize_policy_actions.py /path/to/authorized-firewall-export.csv
```

Output is an aggregate CSV on standard output. The existing report-derived counts in ../evidence/policy-action-counts.csv are not raw events and must not be used as input to this row counter.

The helper was tested on a newly generated benign fixture only. Original class logs were not rerun; compare new output against recorded report totals.
