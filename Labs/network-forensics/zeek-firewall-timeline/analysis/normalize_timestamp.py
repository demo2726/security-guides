"""Convert a supplied offset-aware ISO 8601 timestamp to UTC."""
import argparse
from datetime import datetime, timezone

def normalize(value):
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.utcoffset() is None:
        raise ValueError("Explicit UTC offset required")
    return parsed.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("timestamp")
    args = parser.parse_args()
    try:
        print(normalize(args.timestamp))
    except ValueError as exc:
        parser.exit(2, f"error: {exc}\n")

if __name__ == "__main__":
    main()
