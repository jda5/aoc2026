import re

from utils import load_string


def parse_input() -> tuple[str, int, int]:
    match = re.match(
        r"Seed: (\w+)\nPassword start: (\d+)\nPassword length: (\d+)",
        load_string(),
    )
    if not match:
        raise ValueError("Invalid seed format")

    return match.group(1), int(match.group(2)), int(match.group(3))


def puzzle_one(data: tuple[str, int, int]):
    seed, start, length = data
    N = 1
    while len(seed) <= start - 1 + length:
        seed += seed[N - 1 : (2 * N) - 1][::-1]
        N += 1
    return seed[start - 1 : start - 1 + length]


def puzzle_two(data: tuple[str, int, int]):
    seed, start, length = data
    N = 1
    start += 100000000000000
    # oh dear lord 😅


if __name__ == "__main__":
    data = parse_input()
    print(puzzle_one(data))
    print(puzzle_two())
