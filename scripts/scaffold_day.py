import os

def scaffold_day(day_number):
    # Define the directory structure for the new day
    day_dir = f"days/day{day_number:02d}"
    os.makedirs(day_dir, exist_ok=True)

    # Create README.md for the day
    with open(os.path.join(day_dir, "README.md"), "w") as f:
        f.write(f"# Day {day_number}\n\nDocumentation for Day {day_number}'s puzzle.\n")

    # Create inputs directory and README.md
    inputs_dir = os.path.join(day_dir, "inputs")
    os.makedirs(inputs_dir, exist_ok=True)
    with open(os.path.join(inputs_dir, "README.md"), "w") as f:
        f.write(f"# Inputs for Day {day_number}\n\nInformation about the input files for Day {day_number}.\n")

    # Create src directory and solution.py
    src_dir = os.path.join(day_dir, "src")
    os.makedirs(src_dir, exist_ok=True)
    with open(os.path.join(src_dir, "solution.py"), "w") as f:
        f.write(f"# Solution for Day {day_number}\n\n# Implement the solution here.\n")

    # Create tests directory and test_dayXX.py
    tests_dir = os.path.join(day_dir, "tests")
    os.makedirs(tests_dir, exist_ok=True)
    with open(os.path.join(tests_dir, f"test_day{day_number:02d}.py"), "w") as f:
        f.write(f"# Tests for Day {day_number}\n\n# Implement tests here.\n")

if __name__ == "__main__":
    day_number = int(input("Enter the day number to scaffold: "))
    scaffold_day(day_number)