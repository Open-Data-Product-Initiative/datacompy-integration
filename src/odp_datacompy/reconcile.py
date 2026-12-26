"""Reconcile local CSV deliveries using the DataComPy pandas backend."""

import csv
import json
import math
from pathlib import Path
import sys

import pandas as pd
from datacompy import PandasCompare


def _read_csv(path, key):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        header = next(reader, [])
        if not header or any(not name.strip() for name in header):
            raise ValueError("Expected a CSV header with non-empty column names")
        if len(set(header)) != len(header):
            raise ValueError("CSV header contains duplicate columns")
        if key not in header:
            raise ValueError(f"Missing key column: {key}")
        rows = []
        for row in reader:
            if len(row) != len(header):
                raise ValueError(
                    f"Unexpected field count at CSV line {reader.line_num}"
                )
            rows.append(row)
    frame = pd.DataFrame(rows, columns=header, dtype="string")
    if frame[key].str.strip().eq("").any() or frame[key].duplicated().any():
        raise ValueError(f"Key column {key} must contain unique, non-blank values")
    return frame


def reconcile(source, delivered, *, key, numeric_columns=(), abs_tol=0.0, key_limit=0):
    """Return delivery differences for a unique text key and explicit numeric fields."""
    if not math.isfinite(abs_tol) or abs_tol < 0:
        raise ValueError("Absolute tolerance must be finite and non-negative")
    if key_limit < 0:
        raise ValueError("Key limit must be non-negative")
    if abs_tol and not numeric_columns:
        raise ValueError("Specify a numeric column to use an absolute tolerance")
    left = _read_csv(source, key)
    right = _read_csv(delivered, key)
    for name in numeric_columns:
        if name == key or name not in left or name not in right:
            raise ValueError(f"Expected a shared, non-key numeric column: {name}")
        for frame in (left, right):
            values = frame[name].replace("", pd.NA)
            try:
                numbers = pd.to_numeric(values, errors="raise").astype("float64")
            except (ValueError, OverflowError) as exc:
                raise ValueError(f"Invalid numeric value in column {name}") from exc
            if not numbers[values.notna()].map(math.isfinite).all():
                raise ValueError(f"Non-finite numeric value in column {name}")
            frame[name] = numbers

    # Isolate upstream merge suffixes and reserved column names from CSV headers.
    columns = list(dict.fromkeys([*left.columns, *right.columns]))
    aliases = {name: f"c{index}" for index, name in enumerate(columns)}
    original = {alias: name for name, alias in aliases.items()}
    compare = PandasCompare(
        left.rename(columns=aliases),
        right.rename(columns=aliases),
        join_columns=aliases[key],
        abs_tol=abs_tol,
        rel_tol=0,
        cast_column_names_lower=False,
    )
    mismatches = {
        original[stat["column"]]: int(stat["unequal_cnt"])
        for stat in compare.column_stats
        if stat["column"] != aliases[key] and stat["unequal_cnt"]
    }
    missing = compare.df1_unq_rows
    extra = compare.df2_unq_rows
    source_only = sorted(set(left.columns) - set(right.columns))
    delivery_only = sorted(set(right.columns) - set(left.columns))
    report = {
        "matched": not (
            len(missing) or len(extra) or mismatches or source_only or delivery_only
        ),
        "key": key,
        "source_rows": len(left),
        "delivered_rows": len(right),
        "shared_keys": len(compare.intersect_rows),
        "missing_records": len(missing),
        "extra_records": len(extra),
        "source_only_columns": source_only,
        "delivery_only_columns": delivery_only,
        "mismatches_by_column": mismatches,
    }
    if key_limit:
        report["missing_key_examples"] = missing[aliases[key]].head(key_limit).tolist()
        report["extra_key_examples"] = extra[aliases[key]].head(key_limit).tolist()
    return report


def add_arguments(commands):
    parser = commands.add_parser(
        "reconcile", help="Compare a source and a delivery CSV"
    )
    parser.add_argument("source", type=Path)
    parser.add_argument("delivered", type=Path)
    parser.add_argument("--key", required=True, help="Unique record key in both files")
    parser.add_argument(
        "--numeric-column",
        action="append",
        default=[],
        help="Compare as float64 (repeatable)",
    )
    parser.add_argument("--abs-tol", type=float, default=0.0)
    parser.add_argument(
        "--key-limit",
        type=int,
        default=0,
        help="Include up to N missing and extra key examples",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON (default)")


def run_command(args):
    try:
        report = reconcile(
            args.source,
            args.delivered,
            key=args.key,
            numeric_columns=args.numeric_column,
            abs_tol=args.abs_tol,
            key_limit=args.key_limit,
        )
    except (OSError, ValueError, csv.Error) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return 0 if report["matched"] else 1
