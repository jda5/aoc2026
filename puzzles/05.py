from collections.abc import Callable
from functools import partial

from utils import load_string

# -------------------------------------------------------------------------------- helpers


def append(display: str, value: str) -> str:
    if display == "0":
        return value
    return display + value


def multiply(display: str, value: str) -> str:
    return str(int(display) * int(value))


def divide(display: str, value: str) -> str:
    return str(int(display) // int(value))


def replace(display: str, old: str, new: str) -> str:
    return str(int(display.replace(old, new)))


def octal(display: str) -> str:
    return oct(int(display))[2:]


def backspace(display: str) -> str:
    if len(display) == 1:
        return "0"
    return display[:-1]


def parse_input(input: str) -> list[Callable[..., str]]:
    buttons = []
    for item in input.split():
        if item == "[oct]":
            buttons.append(octal)
            continue
        if item == "[bksp]":
            buttons.append(backspace)
            continue

        item = item[1:-1]
        if item.startswith("*"):
            buttons.append(partial(multiply, value=item[1:]))
        elif item.startswith("/"):
            buttons.append(partial(divide, value=item[1:]))
        elif "->" in item:
            old, new = item.split("->")
            buttons.append(partial(replace, old=old, new=new))
        else:
            buttons.append(partial(append, value=item))

    return buttons


# -------------------------------------------------------------------------------- puzzles


def puzzle_one(buttons: list[Callable[..., str]]) -> int:
    seen: set[str] = {"0"}

    def dfs(display: str = "0", presses: int = 0):
        nonlocal seen, buttons
        if presses >= 3:
            return

        for button in buttons:
            new_display = button(display=display)
            seen.add(new_display)
            dfs(new_display, presses + 1)

    dfs()
    return sum(map(int, seen))


def puzzle_two(buttons: list[Callable[..., str]]) -> int:
    seen: set[str] = {"0"}
    stack = ["0"]

    # getting a maximum recursion depth so am switching to stack based bfs
    while stack:
        display = stack.pop()
        for button in buttons:
            new_display = button(display=display)
            if len(new_display) <= 4 and new_display not in seen:
                seen.add(new_display)
                stack.append(new_display)

    return sum(map(int, seen))


if __name__ == "__main__":
    buttons = parse_input(load_string())
    print(puzzle_one(buttons))
    print(puzzle_two(buttons))
