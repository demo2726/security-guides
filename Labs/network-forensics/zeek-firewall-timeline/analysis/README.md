# Time normalization helper

New offline portfolio example. The source report distinguished session start from firewall log time. The script converts offset-aware ISO 8601 timestamps to UTC and rejects naive timestamps rather than guessing a time zone.

```bash
python3 normalize_timestamp.py 2026-10-29T22:41:09-04:00
```

Expected: `2026-10-30T02:41:09Z`

The input offset is explicitly supplied from the recorded report. Do not assume Eastern time is always UTC-4; determine the correct offset for the actual date and source. The utility is a reproducibility example and was not used to produce the original course timeline.
