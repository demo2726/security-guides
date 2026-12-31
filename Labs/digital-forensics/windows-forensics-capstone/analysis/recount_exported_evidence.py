#!/usr/bin/env python3
"""Portfolio verification helper: inspect saved IA428 text/CSV records read-only.
Print aggregate counts only. Does not read forensic disk or memory images or rehash them.
Newly written for portfolio verification, not an original assignment command.
"""
import argparse
import csv
import io
import json
import re
from zipfile import ZipFile

def read(z, name):
    return z.read(name).decode("utf-8-sig", errors="strict")

def rows(z, name):
    found = []
    for line in read(z, name).splitlines():
        cols = line.split("\t")
        pid = cols[0].strip("* ")
        if pid.isdecimal() and len(cols) >= 10:
            found.append((int(pid), cols[9]))
    if not found:
        raise ValueError(f"No PID rows found in {name}")
    return found

def compare_records(z, name, left, right):
    records = list(csv.DictReader(io.StringIO(read(z, name))))
    if not records:
        raise ValueError(f"No records found in {name}")
    def normalized(value):
        value = value.strip().lower()
        if not re.fullmatch(r"[0-9a-f]{32}", value):
            raise ValueError("Expected 32 hexadecimal MD5 characters")
        return value
    return {
        "total": len(records),
        "matches": sum(normalized(row[left]) == normalized(row[right]) for row in records),
    }

def digest(z, name):
    val = read(z, name).split()[0].lower()
    if not re.fullmatch(r"[0-9a-f]{32}", val):
        raise ValueError("Invalid stored MD5 record")
    return val

def analyze(path, expected=None):
    with ZipFile(path) as z:
        parsed = {p: rows(z, f"P3/{p}.txt") for p in ("pslist", "psscan", "pstree")}
        sets = {p: {r[0] for r in v} for p, v in parsed.items()}
        scan_only = sets["psscan"] - sets["pslist"]
        ended = {r[0] for r in parsed["psscan"] if r[0] in scan_only and r[1] not in ("N/A", "-", "")}
        start = digest(z, "P4_memory_hash_start.txt")
        end = digest(z, "P4_memory_hash_end.txt")
        out = {
            "process_enumeration": {p: {"rows": len(v), "unique_pids": len(sets[p])} for p, v in parsed.items()},
            "scan_only_unique_pids": len(scan_only),
            "scan_only_pids_with_recorded_exit_time": len(ended),
            "project2_hive_md5_record_comparison": compare_records(z, "P2/P2_hive_hashes_comparison (1).csv", "Start_MD5", "End_MD5"),
            "project2_disk_md5_record_comparison": compare_records(z, "P2/P2_image_hashes_comparison_verified (1).csv", "Initial MD5", "Ending MD5"),
            "project4_disk_end_vs_project2_end_record_comparison": compare_records(z, "P4/P4_disk_end_vs_P2_end.csv", "Historical P2 ending MD5", "P4 ending MD5"),
            "project4_memory_start_equals_end": start == end,
            "project4_memory_both_match_supplied_reference": None if expected is None else start == end == expected.lower(),
            "project4_start_disk_record_present": any(n.rsplit("/",1)[-1].lower() == "p4_image_hashes_start.csv" for n in z.namelist()),
            "scope": "Stored output/record validation only; no original image bytes rehashed.",
        }
        return out

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("private_submission_archive", help="Local privately retained Project 4 evidence ZIP")
    parser.add_argument("--expected-memory-md5", help="Optional expected digest from your authorized reference")
    args = parser.parse_args()
    if args.expected_memory_md5 and not re.fullmatch(r"[0-9a-fA-F]{32}", args.expected_memory_md5):
        parser.error("expected digest must have 32 hexadecimal characters")
    print(json.dumps(analyze(args.private_submission_archive, args.expected_memory_md5), indent=2))

if __name__ == "__main__":
    main()
