from collections import deque
from math import sqrt

from utils import load_lines

# -------------------------------------------------------------------------------- helpers


class Light:
    def __init__(self, id: str) -> None:
        self.id = id
        self.connections: set[Light] = set()
        self.pos: tuple[int, int] = (-1, -1)

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Light):
            return self.id == other.id
        return False

    def __hash__(self) -> int:
        return hash(self.id)

    def __str__(self) -> str:
        return f"Light(id={self.id}, pos={self.pos})"


def parse_lights() -> list[Light]:
    lights: dict[str, Light] = {}
    for line in load_lines():
        curr_id, connection_ids = line.split("-")
        if curr_id not in lights:
            lights[curr_id] = Light(curr_id)

        curr = lights[curr_id]

        for conn_id in connection_ids.split(","):
            if conn_id not in lights:
                lights[conn_id] = Light(conn_id)

            neighbor = lights[conn_id]

            curr.connections.add(neighbor)
            neighbor.connections.add(curr)

    return list(lights.values())


def get_corner(lights: list[Light]) -> Light:
    corner: Light | None = None
    for light in lights:
        if len(light.connections) == 2:
            return light

    if corner is None:
        raise RuntimeError("unable to find corner")


def translate(lights: list[Light], trans: tuple[int, int]):
    for light in lights:
        light.pos = (light.pos[0] + trans[0], light.pos[1] + trans[1])


def rotate(lights: list[Light]):
    # rotates clockwise
    for light in lights:
        light.pos = (light.pos[1], -light.pos[0])


def reflect(lights: list[Light]):
    # reflect across y-axis
    for light in lights:
        light.pos = (-light.pos[0], light.pos[1])


def check(lights: list[Light], targets: list[tuple[int, int]]) -> bool:
    for i, target in enumerate(targets):
        if lights[i].pos != target:
            return False
    return True


# -------------------------------------------------------------------------------- puzzles


def puzzle_one(lights: list[Light]):

    # strategy

    # start at the corner lights
    # move diagonally towards the center, the steps are:

    # 1. take both paths (a corner only has two)
    # 2. for both lights see which light they share - this is the light
    #       diagonal to our corner
    # 3. move to this light and treat this new light as the latest corner
    #       - mark off all lights we've visited.
    # Repeat this process sqrt(len(lights)) // 2 times, and we'll be at the centre.

    corner = get_corner(lights)

    seen = set()
    N = int(sqrt(len(lights)) // 2)
    for _ in range(N):
        adjacent = [light for light in corner.connections if light not in seen]
        a, b = adjacent

        mutual = a.connections & b.connections
        mutual.remove(corner)

        corner = mutual.pop()
        seen.update(adjacent)

    return corner.id


def puzzle_two(lights: list[Light]):

    # strategy

    # determine a plausible grid arrangement. this is unlikely
    # to be the true position of the grid - but the relationships between the
    # nodes should be valid.

    # translate, rotate or reflect the grid so that the values of ID 1, 2 and 3
    # map to their correct values.

    corner = get_corner(lights)
    corner.pos = (0, 0)

    node = next(iter(corner.connections))
    node.pos = (1, 0)

    stop = False
    seen: set[Light] = {corner, node}

    while not stop:
        for adjacent in node.connections:
            if adjacent in seen:
                continue

            num_connections = len(adjacent.connections)
            if num_connections == 4:
                continue

            if num_connections == 2:
                stop = True

            break

        adjacent.pos = (node.pos[0] + 1, node.pos[1])  # type: ignore
        seen.add(adjacent)  # type: ignore
        node = adjacent  # type: ignore

    queue = deque(seen)
    while queue:
        node = queue.popleft()
        for adjacent in node.connections:
            if adjacent in seen:
                continue

            adjacent.pos = (node.pos[0], node.pos[1] + 1)
            seen.add(adjacent)
            queue.append(adjacent)

    references: list[Light] = [None, None, None, None]  # type: ignore
    targets = [(47, 30), (29, 59), (56, 35)]
    for light in lights:
        match light.id:
            case "1":
                references[0] = light
            case "2":
                references[1] = light
            case "3":
                references[2] = light
            case "2026":
                references[3] = light

    for _ in range(2):
        reflect(references)
        for _ in range(3):
            one = references[0].pos
            trans = (targets[0][0] - one[0], targets[0][1] - one[1])

            # do the translations
            translate(references, trans)
            if check(references, targets):
                return references[-1]
            rotate(references)


if __name__ == "__main__":
    lights = parse_lights()
    print(puzzle_one(lights))
    print(puzzle_two(lights))
