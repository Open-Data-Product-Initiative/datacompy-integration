import json
from importlib.metadata import distribution
import shlex
import subprocess

import pytest

from odp_datacompy.reconcile import reconcile


def compare(tmp_path, left, right, **options):
    source, delivered = tmp_path / "source.csv", tmp_path / "delivery.csv"
    source.write_text(left, encoding="utf-8")
    delivered.write_text(right, encoding="utf-8")
    return reconcile(source, delivered, key="id", **options)


def test_installed_skill_runs_the_plugin():
    dist = distribution("odp-datacompy")
    (skill_path,) = [
        item
        for item in dist.files
        if item.name == "SKILL.md" and item.parent.name == "odp-datacompy-reconcile"
    ]
    skill = dist.locate_file(skill_path)
    example = (
        skill.read_text(encoding="utf-8")
        .split("## Example\n", 1)[1]
        .split("```sh\n", 1)[1]
        .split("\n```", 1)[0]
    )
    command = shlex.split(example)
    assert command[:3] == ["open-data-products", "datacompy", "reconcile"]
    result = subprocess.run(command, cwd=skill.parent, capture_output=True, text=True)
    assert result.returncode == 1
    report = json.loads(result.stdout)
    assert (report["missing_records"], report["extra_records"]) == (1, 1)
    assert report["missing_key_examples"] == ["003"]
    assert report["extra_key_examples"] == ["004"]
    assert report["mismatches_by_column"] == {"amount": 1}


def test_reordering_and_tolerance(tmp_path):
    result = compare(
        tmp_path,
        "id,v\n001,2.11\n002,\n",
        "v,id\n,002\n2.12,001\n",
        numeric_columns=["v"],
        abs_tol=0.02,
    )
    assert result["matched"]
    assert result["shared_keys"] == 2


def test_exact_values_and_reserved_headers(tmp_path):
    result = compare(tmp_path, "id,_merge,new\n001,001,a\n", "id,_merge,old\n001,1,b\n")
    assert result["mismatches_by_column"] == {"_merge": 1}
    assert result["source_only_columns"] == ["new"]
    assert result["delivery_only_columns"] == ["old"]
    assert "missing_key_examples" not in result


@pytest.mark.parametrize(
    "bad",
    [
        "id,v\na,1\na,2\n",
        "id,v\n,1\n",
        "id,v,v\n",
        "id,v\na,1,2\n",
        "id,v\na\n",
        "other,v\na,b\n",
    ],
)
def test_invalid_csv(tmp_path, bad):
    with pytest.raises(ValueError):
        compare(tmp_path, bad, "id,v\n")


@pytest.mark.parametrize(
    "options",
    [
        {"abs_tol": -1},
        {"abs_tol": float("nan")},
        {"abs_tol": 1},
        {"numeric_columns": ["id"]},
        {"key_limit": -1},
        {"numeric_columns": ["v"]},
    ],
)
def test_invalid_options_or_numeric_data(tmp_path, options):
    with pytest.raises(ValueError):
        compare(tmp_path, "id,v\na,invalid\n", "id,v\na,1\n", **options)


def test_header_only_and_key_only_deliveries(tmp_path):
    assert compare(tmp_path, "id\n", "id\n")["matched"]
    report = compare(tmp_path, "id\na\n", "id\nb\n")
    assert (report["missing_records"], report["extra_records"]) == (1, 1)
    assert report["mismatches_by_column"] == {}


def test_cli_error(tmp_path):
    result = subprocess.run(
        [
            "open-data-products",
            "datacompy",
            "reconcile",
            tmp_path / "absent",
            tmp_path / "absent",
            "--key",
            "id",
        ],
        text=True,
        capture_output=True,
    )
    assert result.returncode == 2
    assert "error" in json.loads(result.stderr)
