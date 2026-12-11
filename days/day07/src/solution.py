import sys
from pathlib import Path
from unittest import result

from days.common.io import load_input_from_cli

marks = {}

def is_at(m: str):
    move = m.split(" ")
    mark, x, y = move[0], int(move[3].split(",")[0]), int(move[3].split(",")[1])
    marks[mark] = (x, y)
    # print(f"   {mark} set at {x},{y}")
    
def is_from(m: str):
    move = m.split(" ")
    mark, offset, from_mark = move[0], move[2], move[4]
    # print(f"is_from {mark} from {from_mark} with offset {offset}")
    if from_mark in marks:
        orig_offset = marks[from_mark]
        add_offset = int(offset.split(",")[0]), int(offset.split(",")[1])
        t = tuple(sum(x) for x in zip(orig_offset, add_offset))
        # print(f"   {from_mark} found in marks {orig_offset} + {add_offset} = {t}")
        marks[mark] = t
        return

def is_between(m: str):
    move = m.split(" ")
    mark, start, end = move[0], move[3], move[5]
    if start in marks and end in marks:
        start_offset = marks[start]
        end_offset = marks[end]
        t = tuple((s + e) // 2 for s, e in zip(start_offset, end_offset))
        # print(f"   {start} and {end} found in marks {start_offset} + {end_offset} = {t}")
        marks[mark] = t
    # print(f"is_between: {mark} between {start} and {end}")


def main() -> None:
    default_input = Path(__file__).resolve().parent.parent / "inputs" / "sample_input.txt"
    input_content = load_input_from_cli(str(default_input))
    # print(f"Input Content: {input_content}")

    result2 = None
    while True:
        for move in input_content.splitlines():
            if "is at" in move:
                is_at(move)
            elif "from" in move:
                is_from(move)
            elif "is between" in move:
                is_between(move)
            # print(f"Marks: {marks}")
        if "SHOVEL" in marks:
            result1 = marks["SHOVEL"]
            break
    
    print(f"Part 1: {result1}")

    # sys.exit()

    result2 = None

    ### WIP

    print(f"Part 2: {result2}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())