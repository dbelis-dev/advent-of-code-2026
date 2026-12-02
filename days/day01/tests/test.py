from days.common.test_helpers import extract_part, run_solution


def test_day01_sample1() -> None:
    expected_part1 = 186276

    stdout = run_solution()

    assert extract_part(stdout, 1) == expected_part1

def test_day01_sample2() -> None:
    expected_part2 = 193050

    stdout = run_solution()

    assert extract_part(stdout, 2) == expected_part2