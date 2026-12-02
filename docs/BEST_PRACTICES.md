# Best Practices for Advent of Code 2026

## Directory Structure
- Each day's puzzle should have its own directory under the `days/` folder.
- Within each day's directory, maintain the following structure:
  - `README.md`: Documentation specific to the day's puzzle.
  - `inputs/`: Directory containing input files for the day's puzzle.
    - `README.md`: Information about the input files.
  - `src/`: Directory containing the solution implementation.
    - `solution.py`: The main solution file for the day's puzzle.
  - `tests/`: Directory containing tests for the solution.
    - `test_dayXX.py`: Test file for the day's solution.

## Coding Standards
- Follow PEP 8 guidelines for Python code.
- Use meaningful variable and function names.
- Write modular code to enhance readability and maintainability.

## Testing
- Ensure that each solution has corresponding tests in the `tests/` directory.
- Use a testing framework like `unittest` or `pytest` for consistency.
- Run tests frequently to catch issues early.

## Documentation
- Document your code and logic in the `README.md` files for each day.
- Include examples and explanations of your thought process and solution approach.

## Version Control
- Use Git for version control.
- Commit changes frequently with clear, descriptive messages.
- Push changes to the remote repository regularly to keep backups.

## Collaboration
- If working in a team, communicate regularly about progress and challenges.
- Review each other's code to ensure quality and share knowledge.

## Input Handling
- Ensure that input files are correctly formatted and placed in the appropriate `inputs/` directory.
- Write code that can handle unexpected input gracefully.

By following these best practices, you can maintain a clean, organized, and efficient Advent of Code project. Happy coding!