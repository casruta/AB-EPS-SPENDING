"""Check that every clean table is listed, described, sourced and tidy.

data/catalog.csv lists the tables. data/data_dictionary.csv describes their columns.
Run this after changing anything under data/clean.
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
TYPES = {"integer": re.compile(r"-?\d+"), "decimal": re.compile(r"-?\d+(\.\d+)?"), "text": re.compile(r".+")}


def read(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, strict=True))


def tidy(name, raw):
    """List formatting faults that make a CSV hard to load or compare."""
    if raw.startswith(b"\xef\xbb\xbf"):
        yield f"{name}: starts with a byte order mark"
    if b"\r" in raw:
        yield f"{name}: uses Windows line endings"
    if not raw.endswith(b"\n"):
        yield f"{name}: last line is incomplete"
    rows = list(csv.reader(raw.decode("utf-8-sig").splitlines()))
    if len({len(row) for row in rows}) != 1:
        yield f"{name}: rows have different numbers of columns"
    if any(cell != cell.strip() for row in rows for cell in row):
        yield f"{name}: a value starts or ends with a space"


def check(data=DATA):
    errors = []
    catalog = {row["file"]: row for row in read(data / "catalog.csv")}
    columns = {}
    for row in read(data / "data_dictionary.csv"):
        columns.setdefault(row["file"], []).append(row)
    present = {path.name for path in (data / "clean").iterdir()} - {"README.md"}
    for label, listed in [("catalog.csv", set(catalog)), ("data_dictionary.csv", set(columns))]:
        errors += [f"{name}: missing from {label}" for name in sorted(present - listed)]
        errors += [f"{name}: listed in {label} but not in data/clean" for name in sorted(listed - present)]
    for name in sorted(present & set(catalog) & set(columns)):
        entry, fields = catalog[name], columns[name]
        if not re.fullmatch(r"[a-z0-9_]+\.csv", name):
            errors.append(f"{name}: use lower case words joined by underscores")
        faults = list(tidy(name, (data / "clean" / name).read_bytes()))
        errors += faults
        if faults:
            continue
        rows = read(data / "clean" / name)
        if not rows or list(rows[0]) != [field["column"] for field in fields]:
            errors.append(f"{name}: columns differ from data_dictionary.csv")
            continue
        for field in fields:
            column, kind = field["column"], TYPES.get(field["type"])
            if kind is None or not field["description"]:
                errors.append(f"{name}, {column}: needs a known type and a description")
                continue
            values = [row[column] for row in rows]
            if "" in values and not field["blank_means"]:
                errors.append(f"{name}, {column}: has blanks that the dictionary does not explain")
            wrong = [value for value in values if value and not kind.fullmatch(value)]
            if wrong:
                errors.append(f"{name}, {column}: {wrong[0]!r} is not {field['type']}")
        key = entry["unique_key"].split(";")
        if not set(key) <= set(rows[0]) or len({tuple(row[k] for k in key) for row in rows}) != len(rows):
            errors.append(f"{name}: {entry['unique_key']} does not identify each row")
        years = [int(row["year"]) for row in rows]
        if [str(len(rows)), str(min(years)), str(max(years))] != [entry["rows"], entry["first_year"], entry["last_year"]]:
            errors.append(f"{name}: row count or years differ from catalog.csv")
        if not entry["title"] or not entry["source"]:
            errors.append(f"{name}: needs a title and a source")
        if any(not url.startswith("https://") for url in entry["source_urls"].split()):
            errors.append(f"{name}: source links must start with https://")
        for path in (entry["source_record"], entry["built_by"]):
            if not (data.parent / path).is_file():
                errors.append(f"{name}: {path} does not exist")
    return errors, len(present), sum(map(len, columns.values()))


if __name__ == "__main__":
    problems, tables, described = check()
    if problems:
        raise SystemExit("\n".join(problems))
    print(f"Checked {tables} clean tables and {described} described columns.")
