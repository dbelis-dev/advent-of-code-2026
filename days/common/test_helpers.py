from __future__ import annotations

import inspect
import re
import subprocess
import sys
from pathlib import Path


def day_paths(test_file: str | Path) -> tuple[Path, Path, Path]:
    """
    Given a test file path (e.g. days/day01/tests/test_day01.py),
    return (ROOT, SOLUTION, SAMPLE_INPUT) for that day.
    """
    root = Path(test_file).resolve().parents[1]  # days/dayXX
    solution = root / "src" / "solution.py"
    sample_input = root / "inputs" / "sample_input.txt"
    return root, solution, sample_input


def _caller_test_file() -> Path:
    this_file = Path(__file__).resolve()
    for frame_info in inspect.stack():
        frame_file = Path(frame_info.filename).resolve()
        if frame_file != this_file:
            return frame_file
    raise RuntimeError("Could not determine caller test file.")


def run_solution() -> str:
    _, solution, sample_input = day_paths(_caller_test_file())
    cmd = [sys.executable, str(solution), "-i", str(sample_input)]
    result = subprocess.run(cmd, check=False, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or f"Process failed with code {result.returncode}")
    return result.stdout.strip()


def extract_part(output: str, part: int) -> int:
    pattern = re.compile(rf"(?im)^\s*part\s*{part}\s*[:=]\s*(-?\d+)\s*$")
    match = pattern.search(output)
    if not match:
        raise ValueError(f"Could not extract Part {part} from output:\n{output}")
    return int(match.group(1))