import re


def normalize_fault_code(code: str) -> str:
    return re.sub(r'[^A-Z0-9]', '', code.upper())
