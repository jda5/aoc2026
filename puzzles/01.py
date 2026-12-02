from collections import Counter

from utils import load_lines


def puzzle_one():
    res = 1
    for item in Counter(load_lines()).most_common(3):
        res *= int(item[0])
    return res


def puzzle_two():
    res = 1
    for item in Counter(load_lines()).most_common(None)[-3:]:
        res *= int(item[0])
    return res


if __name__ == "__main__":
    print(puzzle_one())
    print(puzzle_two())
