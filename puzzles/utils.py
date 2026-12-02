from pathlib import Path


def load_lines(filename: str = "input.txt") -> list[str]:
    filepath = Path(__file__).resolve().parent / filename
    with open(filepath, encoding="utf-8") as file:
        return file.read().splitlines()
