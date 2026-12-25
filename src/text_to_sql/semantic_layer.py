"""Load the small, auditable business-meaning layer used in prompts."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def load_semantic_layer(path: str | Path | None = None) -> dict[str, Any]:
    source = Path(path) if path else Path(__file__).with_name("semantic_layer.json")
    data = json.loads(source.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Semantic layer must be a JSON object.")
    return data


def format_semantic_layer(layer: dict[str, Any]) -> str:
    return json.dumps(layer, indent=2, sort_keys=True)
