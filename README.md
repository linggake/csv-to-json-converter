# csv-to-json-converter

A tiny zero-dependency Python CLI that converts CSV data into a JSON array
of objects, using the header row as keys.

## Usage

```bash
python csv2json.py input.csv                  # print JSON to stdout
python csv2json.py input.csv -o out.json      # write to a file
cat input.csv | python csv2json.py            # read from stdin
python csv2json.py input.csv --indent 2       # pretty-print with 2 spaces
python csv2json.py input.csv --delimiter ';'  # custom delimiter
python csv2json.py input.csv --numbers        # turn "42" into 42
```

## Example

```bash
$ python csv2json.py example.csv
[
  {
    "name": "Ada",
    "age": "36",
    "city": "London"
  },
  {
    "name": "Grace",
    "age": "28",
    "city": "New York"
  },
  {
    "name": "Linus",
    "age": "54",
    "city": "Helsinki"
  }
]
```

With `--numbers`, `age` comes out as a JSON number instead of a string.

## Notes

- Values stay strings by default; only `--numbers` converts them.
- The delimiter is auto-detected from `, ; tab |` when not given.
- Requires Python 3.8+ and nothing else.
