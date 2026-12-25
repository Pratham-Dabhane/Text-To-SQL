import json
from pathlib import Path

import pytest

from scripts.import_spider2_subset import convert


def test_spider2_import_requires_execution_answers(tmp_path: Path):
    source = tmp_path / "source.jsonl"
    target = tmp_path / "target.json"
    source.write_text(json.dumps({"instance_id": "x1", "instruction": "q", "sql": "SELECT 1"}), encoding="utf-8")

    with pytest.raises(ValueError, match="expected_rows"):
        convert(source, target, 5)


def test_spider2_import_converts_small_subset(tmp_path: Path):
    source = tmp_path / "source.jsonl"
    target = tmp_path / "target.json"
    source.write_text(
        json.dumps({"instance_id": "x1", "instruction": "q", "sql": "SELECT 1", "expected_rows": [[1]]}) + "\n",
        encoding="utf-8",
    )

    convert(source, target, 5)
    assert json.loads(target.read_text(encoding="utf-8"))[0]["id"] == "x1"
