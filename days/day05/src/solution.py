from itertools import product
from math import nan
from pathlib import Path
from re import split, sub

from days.common.io import load_input_from_cli


def main() -> None:
    default_input = Path(__file__).resolve().parent.parent / "inputs" / "input.txt"
    input_content = load_input_from_cli(str(default_input))
    # print(f"Input Content: {input_content}")

    buttons = split(r" ", input_content)
    buttons = [sub(r"[^a-zA-Z0-9/*->]", "", btn) for btn in buttons]

    poss_perms = []
    poss_perms = list(product(buttons, repeat=1))
    poss_perms += list(product(buttons, repeat=2))
    poss_perms += list(product(buttons, repeat=3))

    start = ''
    results = []
    for perm in poss_perms:
        for button in perm:
            if len(button) == 1:
                start = str(start) + button
                start.lstrip('0')
                if int(start) not in results:
                    results.append(int(start))
            if len(button) == 2:
                if start == '':
                    continue
                start = int(eval(str(int(start)) + button))
                if start not in results:
                    results.append(start)
            if button ==  "oct":
                if start == '':
                    continue
                start = oct(int(start))
                start = int(start.replace("0o", ""))
                if start not in results:
                    results.append(start)
            if button ==  "bksp":
                start = str(start)[:-1]
                if start != '':  # noqa: SIM102
                    if int(start) not in results:
                        results.append(int(start))
            if "->" in button:
                oper1, oper2 = button.split("->")
                if start == '':
                    start = '0'
                start = str(start).replace(oper1, oper2)
                if int(start) not in results:
                    results.append(int(start))
        start = ''
    
    print(f"Part 1: {sum(results)}")


    poss_perms += list(product(buttons, repeat=4))
    poss_perms += list(product(buttons, repeat=5))
    poss_perms += list(product(buttons, repeat=6))
    

    ### WIP

    print(f"Part 2: {nan}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())