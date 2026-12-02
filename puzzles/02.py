from collections import Counter

from utils import load_string

WAYPOINTS = "roygbv"


def puzzle_one(instructions: str):
    distances = {char: distance for distance, char in enumerate(WAYPOINTS)}
    N = len(WAYPOINTS)

    pos = 0
    res = 0

    for instruction in instructions:
        new = distances[instruction]
        travel = (new - pos) % N
        if travel == 0:
            travel = N
        res += travel
        pos = new

    return res


def puzzle_two():
    # The ideal arrangement is rvbgyo
    counts = Counter(load_string())
    new = ""
    for char in "rvbgyo":
        new += char * counts[char]

    return puzzle_one(new)


if __name__ == "__main__":
    print(puzzle_one(load_string()))
    print(puzzle_two())
