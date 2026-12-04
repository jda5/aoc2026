from utils import load_lines


def puzzle_one(barcodes: list[str]):

    # strategy:

    # break each barcode into windows of length N
    # every window must "overlap" with each other:
    # a letter can't be in the same position as another letter in
    # any other window. question marks are fine.

    res = 0

    for barcode in barcodes:
        for n in range(1, len(barcode)):
            overlap: list[None | str] = [None] * n
            is_valid = True

            i = 0
            while is_valid and i < len(barcode):
                window = barcode[i : i + n]
                for j, char in enumerate(window):
                    if char != "?":
                        if overlap[j] is None:
                            overlap[j] = char

                        elif overlap[j] != char:
                            is_valid = False
                            break

                i += n

            if is_valid:
                res += n
                break

        else:
            # no valid window is found so we need to use the whole barcode
            res += len(barcode)

    return res


def puzzle_two():
    barcodes = load_lines()
    return puzzle_one(["".join(barcodes)])


if __name__ == "__main__":
    print(puzzle_one(load_lines()))
    print(puzzle_two())
