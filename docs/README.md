# Advent of Code 2026 Documentation

Welcome to the Advent of Code 2026 project! This repository contains solutions and documentation for the daily puzzles released during the Advent of Code event.

## Project Structure

The project is organized into the following main directories:

- **days/**: Contains subdirectories for each day's puzzle, including:
  - **README.md**: Documentation specific to the day's puzzle.
  - **inputs/**: Directory containing input files for the puzzle.
  - **src/**: Source code files with the solution implementation.
  - **tests/**: Test files to validate the solution.

- **docs/**: Contains general documentation and best practices for the project.
  - **BEST_PRACTICES.md**: Outlines best practices for coding and project organization.
  - **README.md**: General documentation for the project.

- **scripts/**: Contains utility scripts for project management.
  - **scaffold_day.py**: Script to scaffold a new day's directory structure.
  - **download_inputs.py**: Script to download each day's puzzle input from the official Advent of Code site.

- **pyproject.toml**: Configuration file for the project, specifying dependencies and settings.

## Getting Started

To get started with the project, clone the repository and install the necessary dependencies as specified in the `pyproject.toml` file. Each day's puzzle can be accessed through its respective directory, where you will find the input files, solution code, and tests.

## Running the code and tests

From the root directory:

execute (updating the dayXY)
- poetry run python -m days.dayXY.src.solution

and then testing the code (updating the dayXY)
- poetry run pytest days/dayXY/tests/test.py -q


## Contributing

Contributions are welcome! If you would like to add new features or improve existing ones, please submit a pull request. Make sure to follow the best practices outlined in the `BEST_PRACTICES.md` file.

Happy coding and good luck with the puzzles!