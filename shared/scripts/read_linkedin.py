#!/usr/bin/env python3
"""Read LinkedIn and lead CSV exports into clean JSON records.

Usage:
    python3 read_linkedin.py connections <Connections.csv> [--json]
    python3 read_linkedin.py leads <leads.csv> --map <map.json or map name> [--json]

connections reads the Connections.csv file from a LinkedIn data export.
The file starts with note lines before the header, so the header row is
detected rather than assumed. Output fields: first_name, last_name,
full_name, profile_url, email, company, title, connected_on.

leads reads a lead CSV from any source (Sales Navigator list exporters,
Clay, a CRM) using a column map. --map takes a path, or the name of a map
in the data/lead-maps/ folder next to this script's folder (for example
"clay"). A map lists, for each output field, the column names that may
hold it, and which fields are required:

    {
      "name": "Clay table (example)",
      "columns": {"full_name": ["Full Name", "Name"], "title": ["Job Title"]},
      "required": ["title"]
    }

Every record also gets an id and a subject line, ready to become the
"subject" of an evaluation for score.py in batch mode.

Handles: UTF-8 with or without BOM, header on any of the first 50 rows,
columns in any order, quoted fields with commas, empty rows, and Windows
line endings. A required column that is missing is an error, never a
silently empty field.

Exit codes: 0 read, 2 invalid input (missing file, no header, missing
required column, bad map).
"""

import argparse
import csv
import datetime
import io
import json
import os
import sys

HEADER_SCAN_ROWS = 50
FIELDS = [
    "first_name", "last_name", "full_name", "title", "company", "profile_url", "email",
    "company_size", "industry", "location", "company_domain", "connected_on", "notes",
]
CONNECTIONS_COLUMNS = {
    "first_name": ["First Name"],
    "last_name": ["Last Name"],
    "profile_url": ["URL", "Profile URL"],
    "email": ["Email Address", "Email"],
    "company": ["Company"],
    "title": ["Position", "Title"],
    "connected_on": ["Connected On"],
}
CONNECTIONS_REQUIRED = ["first_name", "last_name"]
DATE_FORMATS = ["%d %b %Y", "%d %B %Y", "%Y-%m-%d", "%d-%b-%y", "%d-%b-%Y", "%b %d, %Y", "%B %d, %Y"]


class InputError(Exception):
    pass


def norm(text):
    return " ".join((text or "").replace("﻿", "").strip().lower().split())


def read_rows(path):
    try:
        with open(path, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        raise InputError("cannot read %s: %s" % (path, exc.strerror or exc))
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise InputError("%s is not UTF-8 text. Save it as CSV UTF-8 and try again." % path)
    try:
        return list(csv.reader(io.StringIO(text, newline="")))
    except csv.Error as exc:
        raise InputError("%s is not a readable CSV file: %s" % (path, exc))


def find_header(rows, columns, required):
    """Return (row index, {field: column index}) for the first row that holds every required column."""
    wanted = {field: [norm(name) for name in names] for field, names in columns.items()}
    best = None
    for index, row in enumerate(rows[:HEADER_SCAN_ROWS]):
        cells = [norm(cell) for cell in row]
        found = {}
        for field, names in wanted.items():
            for name in names:
                if name in cells:
                    found[field] = cells.index(name)
                    break
        if all(field in found for field in required) and found:
            return index, found
        if best is None or len(found) > len(best[1]):
            best = (index, found)
    return None, best[1] if best else {}


def missing_columns_message(kind, columns, required, rows):
    expected = "; ".join("%s: %s" % (field, " or ".join(repr(n) for n in columns[field])) for field in required)
    sample = next((row for row in rows[:HEADER_SCAN_ROWS] if any(cell.strip() for cell in row) and len(row) > 1), None)
    seen = ", ".join(repr(c.strip()) for c in sample) if sample else "nothing"
    return "no header row with the required %s columns found. Expected %s. First row with several columns: %s" % (kind, expected, seen)


def parse_date(value):
    value = value.strip()
    for fmt in DATE_FORMATS:
        try:
            return datetime.datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            continue
    return None


def build_records(rows, header_index, found, kind, warnings):
    records = []
    skipped = 0
    width = len(rows[header_index])
    for offset, row in enumerate(rows[header_index + 1:], header_index + 2):
        if not any(cell.strip() for cell in row):
            skipped += 1
            continue
        if len(row) > width and any(cell.strip() for cell in row[width:]):
            warnings.append("line %d has more cells than the header; extra cells ignored" % offset)
        record = {field: None for field in FIELDS}
        for field, column in found.items():
            value = row[column].strip() if column < len(row) else ""
            record[field] = value or None
        if record["connected_on"]:
            iso = parse_date(record["connected_on"])
            if iso:
                record["connected_on"] = iso
            else:
                warnings.append("line %d: could not read date %r; kept as written" % (offset, record["connected_on"]))
        if not record["full_name"]:
            parts = [p for p in (record["first_name"], record["last_name"]) if p]
            record["full_name"] = " ".join(parts) or None
        elif not record["first_name"] and not record["last_name"]:
            pieces = record["full_name"].split(None, 1)
            record["first_name"] = pieces[0]
            record["last_name"] = pieces[1] if len(pieces) > 1 else None
        if not record["full_name"]:
            warnings.append("line %d has no name; kept without one" % offset)
        index = len(records) + 1
        record["id"] = "%s-%04d" % (kind, index)
        record["source_line"] = offset
        subject = record["full_name"] or record["id"]
        role = " at ".join(p for p in (record["title"], record["company"]) if p)
        record["subject"] = "%s, %s" % (subject, role) if role else subject
        records.append(record)
    return records, skipped


def read_connections(path):
    rows = read_rows(path)
    header_index, found = find_header(rows, CONNECTIONS_COLUMNS, CONNECTIONS_REQUIRED)
    if header_index is None:
        raise InputError(missing_columns_message("connections", CONNECTIONS_COLUMNS, CONNECTIONS_REQUIRED, rows))
    warnings = []
    for field in CONNECTIONS_COLUMNS:
        if field not in found:
            warnings.append("column for %s not found (%s); the field is empty" % (field, " or ".join(CONNECTIONS_COLUMNS[field])))
    records, skipped = build_records(rows, header_index, found, "connection", warnings)
    return result("connections", path, header_index, records, skipped, warnings, None)


def default_maps_dir():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.normpath(os.path.join(here, "..", "data", "lead-maps"))


def load_map(spec):
    path = spec
    if not os.path.isfile(path):
        candidate = os.path.join(default_maps_dir(), spec if spec.endswith(".json") else spec + ".json")
        if os.path.isfile(candidate):
            path = candidate
        else:
            raise InputError("map %r not found as a file or in %s" % (spec, default_maps_dir()))
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError) as exc:
        raise InputError("cannot read map %s: %s" % (path, exc))
    columns = data.get("columns") if isinstance(data, dict) else None
    if not isinstance(columns, dict) or not columns:
        raise InputError("map %s needs a non-empty 'columns' object" % path)
    clean = {}
    for field, names in columns.items():
        if field not in FIELDS:
            raise InputError("map %s: unknown field %r. Allowed: %s" % (path, field, ", ".join(FIELDS)))
        names = [names] if isinstance(names, str) else names
        if not isinstance(names, list) or not names or not all(isinstance(n, str) and n.strip() for n in names):
            raise InputError("map %s: %s needs a column name or a list of column names" % (path, field))
        clean[field] = names
    required = data.get("required", [])
    if not isinstance(required, list) or any(field not in clean for field in required):
        raise InputError("map %s: every field in 'required' must be in 'columns'" % path)
    if "full_name" not in clean and "first_name" not in clean:
        raise InputError("map %s: needs full_name or first_name in 'columns'" % path)
    return {"path": path, "name": data.get("name") or os.path.basename(path), "columns": clean, "required": required}


def read_leads(path, map_spec):
    mapping = load_map(map_spec)
    rows = read_rows(path)
    columns, required = mapping["columns"], list(mapping["required"])
    header_index, found = find_header(rows, columns, required)
    if header_index is None or not found:
        raise InputError(missing_columns_message("lead", columns, required or list(columns), rows))
    if "full_name" not in found and "first_name" not in found:
        raise InputError("no name column found. Expected one of: %s" % ", ".join(repr(n) for n in columns.get("full_name", []) + columns.get("first_name", [])))
    warnings = []
    for field in columns:
        if field not in found:
            warnings.append("optional column for %s not found (%s); the field is empty" % (field, " or ".join(columns[field])))
    records, skipped = build_records(rows, header_index, found, "lead", warnings)
    return result("leads", path, header_index, records, skipped, warnings, mapping)


def result(kind, path, header_index, records, skipped, warnings, mapping):
    data = {
        "kind": kind,
        "file": os.path.basename(path),
        "header_line": header_index + 1,
        "count": len(records),
        "skipped_empty_rows": skipped,
        "warnings": warnings,
        "records": records,
    }
    if mapping:
        data["map"] = {"name": mapping["name"], "path": mapping["path"]}
    return data


def format_text(data):
    lines = ["%s: %d %s read from %s (header on line %d, %d empty rows skipped)." % (
        data["kind"].capitalize(), data["count"], data["kind"], data["file"], data["header_line"], data["skipped_empty_rows"])]
    if data.get("map"):
        lines.append("Column map: %s" % data["map"]["name"])
    if data["records"]:
        lines.append("")
        lines.append("| Id | Name | Title | Company | Connected on |")
        lines.append("|---|---|---|---|---|")
        for record in data["records"][:10]:
            cells = [record["id"], record["full_name"], record["title"], record["company"], record["connected_on"]]
            lines.append("| %s |" % " | ".join((c or "").replace("|", "/") for c in cells))
        if data["count"] > 10:
            lines.append("")
            lines.append("Showing 10 of %d. Use --json for every record." % data["count"])
    if data["warnings"]:
        lines.append("")
        lines.append("Warnings:")
        lines.extend("- %s" % w for w in data["warnings"])
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Read LinkedIn and lead CSV exports into JSON.")
    sub = parser.add_subparsers(dest="command")
    p_conn = sub.add_parser("connections", help="read Connections.csv from a LinkedIn data export")
    p_conn.add_argument("file")
    p_conn.add_argument("--json", action="store_true")
    p_leads = sub.add_parser("leads", help="read a lead CSV with a column map")
    p_leads.add_argument("file")
    p_leads.add_argument("--map", required=True, help="map file path or map name in data/lead-maps/")
    p_leads.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    if not args.command:
        parser.print_help(sys.stderr)
        return 2
    try:
        data = read_connections(args.file) if args.command == "connections" else read_leads(args.file, args.map)
    except InputError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    print(json.dumps(data, indent=2, ensure_ascii=False) if args.json else format_text(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
