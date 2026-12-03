from utils import load_lines


def _is_tree(wood: list[str], row: int, col: int) -> bool:

    if not (0 <= row < len(wood)):
        return False

    if not (0 <= col < len(wood[row])):
        return False

    return wood[row][col] == "#"


def puzzle_one():

    # strategy (brute force):

    # gather all tree indexes in a row.
    # then check if row + distance between the tree indexes
    # is also a tree

    wood = load_lines()
    res = 0

    for row, trees in enumerate(wood):
        indexes: list[int] = []
        for col, space in enumerate(trees):
            if space == "#":
                indexes.append(col)

        for i, upper_left in enumerate(indexes):
            for upper_right in indexes[i + 1 :]:
                new_row = row + (upper_right - upper_left)

                if not _is_tree(wood, new_row, upper_left):
                    continue

                if not _is_tree(wood, new_row, upper_right):
                    continue

                res += 1

    return res


def puzzle_two():

    # strategy (brute force):

    # gather all tree locations, ordered top to bottom, left to right
    # get the manhatten distance between each tree pair
    # check that this forms a square

    # may need to watch out for duplicates

    wood = load_lines()
    res = 0

    locs: list[tuple] = []
    for row, trees in enumerate(wood):
        for col, space in enumerate(trees):
            if space == "#":
                locs.append((row, col))

    for i, upper_left in enumerate(locs):
        for upper_right in locs[i + 1 :]:
            drow = upper_right[1] - upper_left[1]
            dcol = upper_right[0] - upper_left[0]
            if dcol <= 0 or drow < 0:
                # don't evaluate duplicate squares
                continue

            if not _is_tree(wood, upper_left[0] - drow, upper_left[1] + dcol):
                continue

            if not _is_tree(wood, upper_right[0] - drow, upper_right[1] + dcol):
                continue

            res += 1

    return res


if __name__ == "__main__":
    print(puzzle_one())
    print(puzzle_two())
