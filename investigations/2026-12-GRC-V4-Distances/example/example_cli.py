"""Command-line output shared by the three distance checks."""
import argparse
import json
from pathlib import Path


def run_check(check, description):
    """Run the check with assertions enabled and optionally save its complete result."""
    summary = description.partition("\n")[0] if description else None
    parser = argparse.ArgumentParser(description=summary)
    parser.add_argument("--output", type=Path, help="write the complete result as JSON")
    args = parser.parse_args()
    if not __debug__:
        parser.error("run Python with assertions enabled to verify the calculation")
    result = check()
    if args.output:
        with args.output.open("w", encoding="utf-8") as stream:
            json.dump(result, stream, indent=2, allow_nan=False)
            stream.write("\n")
