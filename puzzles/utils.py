from pathlib import Path

TOP = Path(__file__).resolve().parent


def load_lines(filename: str = "input.txt") -> list[str]:
    with open(TOP / filename, encoding="utf-8") as file:
        return file.read().splitlines()


def load_string(filename: str = "input.txt") -> str:
    with open(TOP / filename, encoding="utf-8") as file:
        return file.read().strip()
