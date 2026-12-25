"""Convert a small, locally prepared Spider 2.x subset to TextQL eval JSON.

The source JSONL must contain ``instance_id``, ``instruction`` (or ``question``),
``gold_sql`` (or ``sql``), and ``expected_rows``. Spider datasets that require
cloud execution must be executed first; this script never invents answers.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def convert(source: Path, target: Path, limit: int) -> None:
    cases = []
    for line in source.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        item = json.loads(line)
        question = item.get("instruction") or item.get("question")
        sql = item.get("gold_sql") or item.get("sql")
        if not question or not sql or "expected_rows" not in item:
            raise ValueError(
                "Each selected item needs instance_id, instruction/question, "
                "gold_sql/sql, and expected_rows."
            )
        cases.append({
            "id": item["instance_id"],
            "question": question,
            "sql": sql,
            "expected_rows": item["expected_rows"],
        })
        if len(cases) == limit:
            break
    if not cases:
        raise ValueError("The source JSONL contained no convertible cases.")
    target.write_text(json.dumps(cases, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    if args.limit < 1:
        raise ValueError("--limit must be positive")
    convert(args.source, args.target, args.limit)


if __name__ == "__main__":
    main()
