from __future__ import annotations
from typing import Dict, Iterable, List, Optional
import json
from pathlib import Path

try:
    from datasets import load_dataset  # type: ignore
    _HAS_HF = True
except Exception:
    _HAS_HF = False

def load_samsum(split: str = "validation", limit: Optional[int] = None):
    """
    Returns an iterator of dicts: {'dialogue': str, 'summary': str}
    Prefers 🤗 Datasets; falls back to local JSONL at data/samsum_{split}.jsonl.
    Each JSONL line should contain keys: 'dialogue', 'summary'.
    """
    if _HAS_HF:
        ds = load_dataset("samsum", split=split)
        if limit:
            ds = ds.select(range(min(limit, len(ds))))
        for row in ds:
            yield {"dialogue": row["dialogue"], "summary": row["summary"]}
    else:
        path = Path(__file__).resolve().parent.parent / "data" / f"samsum_{split}.jsonl"
        if not path.exists():
            raise FileNotFoundError(f"Local fallback not found: {path}. Install `datasets` or add JSONL.")
        count = 0
        with path.open("r", encoding="utf-8") as f:
            for line in f:
                obj = json.loads(line)
                yield {"dialogue": obj["dialogue"], "summary": obj["summary"]}
                count += 1
                if limit and count >= limit:
                    break
