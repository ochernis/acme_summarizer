from __future__ import annotations
import re
from typing import List

SENT_SPLIT_REGEX = re.compile(r'(?<=[.!?])\s+(?=[A-Z0-9\"\'\(\[])')

def normalize_dialogue(text: str) -> str:
    # Basic cleanup: unify whitespace
    text = text.replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

def split_sentences(text: str) -> List[str]:
    # Split lines (dialogue turns) further into sentences; keep speaker tags where possible
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    sentences: List[str] = []
    for ln in lines:
        parts = SENT_SPLIT_REGEX.split(ln)
        for p in parts:
            s = p.strip()
            if s:
                sentences.append(s)
    return sentences
