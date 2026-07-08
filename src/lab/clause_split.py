import re


def split_clauses(text: str) -> list[str]:
    parts = re.split(r'[.!?;,]+\s*', text.strip())
    return [p for p in parts if p]
