from pathlib import Path

from days.common.io import load_input_from_cli


def main() -> None:
    default_input = Path(__file__).resolve().parent.parent / "inputs" / "input.txt"
    input_content = load_input_from_cli(str(default_input))

    topN = 3
    hash = {}
    for line in input_content.splitlines():
        if line in hash:
            hash[line] += 1
        else:
            hash[line] = 1
    sorted_hash = dict(sorted(hash.items(), key=lambda item: item[1], reverse=True))
    values_hash = list(map(int, sorted_hash.keys()))
    mult = 1
    topN_values = values_hash[:topN]
    # print(f"Top Values: {topN_values}")
    for c in topN_values:
        mult *= c
    print(f"Part 1: {mult}")

    mult = 1
    values_hash = list(map(int, sorted_hash.keys()))
    mult = 1
    bottomN_values = values_hash[-topN:]
    # print(f"Bottom Values: {bottomN_values}")
    for c in bottomN_values:
        mult *= c
    print(f"Part 2: {mult}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())