from pathlib import Path

from days.common.io import load_input_from_cli
from days.common.strings import wrap_slice


def main() -> None:
    default_input = Path(__file__).resolve().parent.parent / "inputs" / "input.txt"
    input_content = load_input_from_cli(str(default_input))
    waypoints = "roygbv"

    index = waypoints.index("r")
    wrapped = wrap_slice(waypoints, index + 1, index + len(waypoints) + 1)
    sum = 0
    for c in input_content:
        index = wrapped.index(c)
        sum += index + 1
        wrapped = wrap_slice(wrapped, index + 1, index + len(waypoints) + 1)

    print(f"Part 1: {sum}")


    wrapped_waypoints = wrap_slice(waypoints, 1, 1)
    rearranged_input = ""
    for w in wrapped_waypoints[::-1]:
        if w in input_content:
            cnt = input_content.count(w)
            rearranged_input += w * cnt

    index = waypoints.index("r")
    wrapped = wrap_slice(waypoints, index + 1, index + len(waypoints) + 1)
    sum = 0
    for c in rearranged_input:
        index = wrapped.index(c)
        sum += index + 1
        wrapped = wrap_slice(wrapped, index + 1, index + len(waypoints) + 1)

    print(f"Part 2: {sum}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())