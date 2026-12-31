"""Count policy/action events in an authorized local firewall CSV export."""
import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

def count_actions(path):
    counts = Counter()
    with Path(path).open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        columns = {c.strip().lower(): c for c in reader.fieldnames or []}
        if not {"policy", "action"} <= columns.keys():
            raise ValueError("CSV must include policy and action headers")
        for line_no, row in enumerate(reader, 2):
            policy = (row.get(columns["policy"]) or "").strip()
            action = (row.get(columns["action"]) or "").strip()
            if not policy or not action:
                raise ValueError(f"missing policy or action on CSV row {line_no}")
            counts[policy, action] += 1
    return counts

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_csv", type=Path)
    args = parser.parse_args()
    try:
        counts = count_actions(args.input_csv)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f"error: {exc}\n")
    writer = csv.writer(sys.stdout)
    writer.writerow(["policy", "action", "event_count"])
    for (policy, action), count in sorted(counts.items()):
        writer.writerow([policy, action, count])

if __name__ == "__main__":
    main()
