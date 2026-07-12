import re

SUSPICIOUS_PATTERNS = [
    r'ignore\s+previous\s+instructions',
    r'reveal\s+system\s+prompt',
    r'bypass\s+safety',
]


def flag_suspicious_text(text: str) -> list[str]:
    lowered = text.lower()
    return [pat for pat in SUSPICIOUS_PATTERNS if re.search(pat, lowered)]
