from math import nan
from operator import ne
from pathlib import Path

from days.common.io import load_input_from_cli


def main() -> None:
    default_input = Path(__file__).resolve().parent.parent / "inputs" / "input.txt"
    input_content = load_input_from_cli(str(default_input))

    tree_coords = []
    y = 0
    for line in input_content.splitlines():
        for x, char in enumerate(line):
            if char == "#":
                tree_coords.append((y,x))
        y += 1  # noqa: SIM113

    count = 0
    for i in range(len(tree_coords)):
        x,y = tree_coords[i]
        next_tree_coords = []
        for j in range(i + 1, len(tree_coords)):
            other_x, other_y = tree_coords[j]
            if x == other_x and y == other_y:
                continue
            if y == other_y:
                next_tree_coords.append((other_x, other_y))

        for tree in next_tree_coords:
            other_x, other_y = tree
            side = other_x - x
            if (x, y+side) in tree_coords and (x+side, y+side) in tree_coords:
                count += 1

    print(f"Part 1: {count}")


    print(f"Part 2: {nan}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())