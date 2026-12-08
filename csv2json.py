#!/usr/bin/env python3
"""csv2json -- convert CSV data to JSON, with zero dependencies.

Reads CSV from a file (or stdin) and writes a JSON array of objects,
one per data row, using the header row as keys.

Usage:
    python csv2json.py input.csv                  # print JSON to stdout
    python csv2json.py input.csv -o out.json      # write to a file
    cat input.csv | python csv2json.py            # read from stdin
    python csv2json.py input.csv --indent 2       # pretty-print with 2 spaces
    python csv2json.py input.csv --delimiter ';'  # custom delimiter
    python csv2json.py input.csv --numbers        # convert numeric strings

Values are kept as strings by default; pass --numbers to turn
"42" into 42 and "3.14" into 3.14 (leaving empty strings alone).
"""

import argparse
import csv
import json
import sys


def looks_numeric(value):
    """Return the int/float for a numeric-looking string, else None."""
    if value == "" or value is None:
        return None
    try:
        return int(value)
    except ValueError:
        pass
    try:
        return float(value)
    except ValueError:
        return None


def convert(rows, numbers=False):
    """Turn an iterable of dict rows into a list of JSON-ready objects."""
    out = []
    for row in rows:
        if numbers:
            converted = {}
            for k, v in row.items():
                num = looks_numeric(v) if isinstance(v, str) else None
                converted[k] = num if num is not None else v
            row = converted
        out.append(row)
    return out


def sniff_delimiter(sample, explicit=None):
    """Guess the delimiter from a text sample, unless one was given."""
    if explicit:
        return explicit
    try:
        return csv.Sniffer().sniff(sample, delimiters=",;\t|").delimiter
    except csv.Error:
        return ","


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Convert CSV to a JSON array of objects.")
    parser.add_argument("input", nargs="?", default="-",
                        help="CSV file to read (default: stdin)")
    parser.add_argument("-o", "--output", default="-",
                        help="JSON file to write (default: stdout)")
    parser.add_argument("--indent", type=int, default=2,
                        help="JSON indent spaces (default: 2)")
    parser.add_argument("--delimiter", default=None,
                        help="CSV delimiter (default: auto-detect)")
    parser.add_argument("--numbers", action="store_true",
                        help="convert numeric-looking values to numbers")
    args = parser.parse_args(argv)

    if args.input == "-":
        text = sys.stdin.read()
    else:
        with open(args.input, newline="", encoding="utf-8") as f:
            text = f.read()

    delimiter = sniff_delimiter(text[:4096], args.delimiter)
    reader = csv.DictReader(text.splitlines(), delimiter=delimiter)
    if reader.fieldnames is None:
        print("csv2json: no header row found", file=sys.stderr)
        return 1

    data = convert(reader, numbers=args.numbers)
    payload = json.dumps(data, indent=args.indent, ensure_ascii=False)

    if args.output == "-":
        print(payload)
    else:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(payload + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
