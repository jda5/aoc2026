import re
from copy import copy
from dataclasses import dataclass

from utils import load_lines

COOR_REGEX = re.compile(r"([A-Z]+) is at ([0-9\+\-]+),([0-9\+\-]+)")
RELATIVE_REGEX = re.compile(r"([A-Z]+) is ([0-9\+\-]+),([0-9\+\-]+) from ([A-Z]+)")
BETWEEN_REGEX = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")


@dataclass
class Coordinate:
    x: int
    y: int

    def __str__(self) -> str:
        return f"{self.x},{self.y}"


class Location:
    def __init__(self, id: str, pos: Coordinate | None = None) -> None:
        self.id = id
        self.pos = pos
        self.instructions: list[tuple] = []

    def __str__(self) -> str:
        return f"Location(id={self.id}, pos=({self.pos}), instructions={self.instructions})"


type LocationMap = dict[str, Location]


def get_locations() -> LocationMap:

    locations = {}

    def post_location(id: str) -> Location:
        nonlocal locations
        if id not in locations:
            locations[id] = Location(id=id)
        return locations[id]

    for instructions in load_lines():
        match = COOR_REGEX.match(instructions)
        if match is not None:
            loc = post_location(match.group(1))
            loc.pos = Coordinate(x=int(match.group(2)), y=int(match.group(3)))

        match = RELATIVE_REGEX.match(instructions)
        if match is not None:
            loc = post_location(match.group(1))
            ref = post_location(match.group(4))
            loc.instructions.insert(
                0,
                (
                    "RELATIVE",
                    int(match.group(2)),
                    int(match.group(3)),
                    ref.id,
                ),
            )

            # if not ref.instructions:
            ref.instructions.append(
                (
                    "RELATIVE",
                    -int(match.group(2)),
                    -int(match.group(3)),
                    loc.id,
                )
            )

        match = BETWEEN_REGEX.match(instructions)
        if match is not None:
            loc = post_location(match.group(1))
            start = post_location(match.group(2))
            end = post_location(match.group(3))
            loc.instructions.insert(
                0,
                (
                    "BETWEEN",
                    start.id,
                    end.id,
                ),
            )
            start.instructions.append(
                (
                    "START",
                    loc.id,
                    end.id,
                )
            )
            end.instructions.append(
                (
                    "END",
                    start.id,
                    loc.id,
                )
            )

    return locations


def puzzle_one(target: str, locations: LocationMap):
    def get_coordinates(loc: Location) -> Coordinate:
        if loc.pos:
            return loc.pos

        for instruction in loc.instructions:
            if instruction[0] == "BETWEEN":
                start = locations[instruction[1]]
                end = locations[instruction[2]]

                start.pos = get_coordinates(start)
                end.pos = get_coordinates(end)

                loc.pos = Coordinate(
                    x=int((start.pos.x + end.pos.x) / 2),
                    y=int((start.pos.y + end.pos.y) / 2),
                )
                return loc.pos

            if instruction[0] == "RELATIVE":
                dx = instruction[1]
                dy = instruction[2]

                ref = locations[instruction[3]]
                ref.pos = get_coordinates(ref)

                loc.pos = Coordinate(
                    x=ref.pos.x + dx,
                    y=ref.pos.y + dy,
                )
                return loc.pos

            if instruction[0] == "END":
                start = locations[instruction[1]]
                mid = locations[instruction[2]]

                start.pos = get_coordinates(start)
                mid.pos = get_coordinates(mid)

                loc.pos = Coordinate(
                    x=(2 * mid.pos.x) - start.pos.x,
                    y=(2 * mid.pos.y) - start.pos.y,
                )
                return loc.pos

            if instruction[0] == "START":
                mid = locations[instruction[1]]
                end = locations[instruction[2]]

                end.pos = get_coordinates(end)
                mid.pos = get_coordinates(mid)

                loc.pos = Coordinate(
                    x=mid.pos.x - (end.pos.x - mid.pos.x),
                    y=mid.pos.y - (end.pos.y - mid.pos.y),
                )
                return loc.pos

        raise RuntimeError(f"unable to get coordinate for location: {loc}")

    return get_coordinates(locations[target])


def puzzle_two(locations: LocationMap):

    # follow the path to get all involved locations.
    # try to get the positions of each location in reverse (starting at the top)

    stacks = []


if __name__ == "__main__":
    locations = get_locations()
    print(puzzle_one("SHOVEL", locations))
    # print(puzzle_two("X", locations))
