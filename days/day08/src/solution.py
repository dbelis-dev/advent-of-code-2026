import sys
from pathlib import Path

from days.common.io import load_input_from_cli


def grow_seed(seed: str, start: int) -> str:
    s = seed[start-1:start+start-1]
    # print(f"Growing seed: {seed}, start: {start}, substring: {s}")
    seed += s[::-1]  # Append the reverse of the substring to the seed
    return seed

def main() -> None:
    default_input = Path(__file__).resolve().parent.parent / "inputs" / "sample_input.txt"
    input_content = load_input_from_cli(str(default_input))
    input_lines = input_content.splitlines()
    seed = input_lines[0].split(": ")[1]
    start = int(input_lines[1].split(": ")[1])
    length = int(input_lines[2].split(": ")[1])
    print(f"Input Content: {seed} {start} {length}")

    seed_plus = seed
    n = 1
    while True:
        # print(f"Step {n} Seed Plus: {seed_plus}")
        seed_plus = grow_seed(seed_plus, n)
        if  len(seed_plus) >= start + length:
            break
        n += 1
        if n % 60 == 0:
            sys.stdout.write(".")
            sys.stdout.flush()
    
    print(f"Part 1: {seed_plus[start-1:start+length-1]}")


    ### WIP

    print(f"Part 2: {None}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())