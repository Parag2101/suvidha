"""Detect exact overlap among split example IDs and normalized source text."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from common import clean_text


def normalized_text(record: dict) -> str:
    documents = record.get("documents") or []
    text = "\n".join(str(document.get("text", "")) for document in documents)
    return clean_text(text).casefold()


def split_keys(path: Path) -> set[str]:
    keys = set()
    with path.open("r", encoding="utf-8") as stream:
        for line in stream:
            if not line.strip():
                continue
            record = json.loads(line)
            example_id = record.get("example_id")
            if isinstance(example_id, str) and example_id.strip():
                keys.add(f"id:{example_id.strip()}")
            text = normalized_text(record)
            if text:
                document_hash = hashlib.sha256(text.encode("utf-8")).hexdigest()
                keys.add(f"text:{document_hash}")
    return keys


def contamination(train: Path, validation: Path, test: Path) -> dict[str, object]:
    train_keys = split_keys(train)
    validation_keys = split_keys(validation)
    test_keys = split_keys(test)
    train_test = sorted(train_keys & test_keys)
    validation_test = sorted(validation_keys & test_keys)
    train_validation = sorted(train_keys & validation_keys)
    return {
        "train_test_overlap": len(train_test),
        "validation_test_overlap": len(validation_test),
        "train_validation_overlap": len(train_validation),
        "contamination_detected": bool(train_test or validation_test or train_validation),
        "sample_train_test_overlaps": train_test[:20],
    }
