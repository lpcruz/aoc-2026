from pathlib import Path


def parse_lines(filepath: str) -> list[str]:
    """Read a file and return a list of stripped, non-empty lines."""
    text = Path(filepath).read_text(encoding="utf-8")
    return [line.strip() for line in text.splitlines() if line.strip()]


def parse_ints(filepath: str) -> list[int]:
    """Read a file of numbers (one per line) and return a list of ints."""
    return [int(line) for line in parse_lines(filepath)]
