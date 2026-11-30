from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "src/functions/test_function_keyword_arguments.py"

print("Python version:", sys.version.split()[0])

# 1. Run the original tests.
print("\nRunning original tests...")
original = subprocess.run(
    [sys.executable, "-m", "pytest", "-v", str(SOURCE)],
    cwd=ROOT,
    text=True,
)

if original.returncode != 0:
    sys.exit("Original tests failed.")

# 2. Create a temporary mutant.
source_text = SOURCE.read_text()

correct_line = (
    "message += 'Lovely plumage, the ' + parrot_type + '. '"
)
mutated_line = (
    "message += 'Lovely plumage, the ' + action + '. '"
)

if source_text.count(correct_line) != 1:
    sys.exit("Could not locate the exact line for mutation.")

mutant_text = source_text.replace(correct_line, mutated_line, 1)

# 3. Run only the new regression test against the mutant.
with tempfile.TemporaryDirectory() as temp_dir:
    mutant_file = Path(temp_dir) / "test_function_keyword_arguments.py"
    mutant_file.write_text(mutant_text)

    print("\nRunning regression test against temporary mutant...")

    mutant = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "-v",
            "-k",
            "test_parrot_with_neighboring_keyword_values",
            str(mutant_file),
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
    )

    print(mutant.stdout)
    if mutant.stderr:
        print(mutant.stderr)

    if mutant.returncode == 0:
        sys.exit("ERROR: The regression test did not catch the mutant.")

    if "test_parrot_with_neighboring_keyword_values FAILED" not in mutant.stdout:
        sys.exit("ERROR: The mutant failed for an unexpected reason.")

    print("SUCCESS: The regression test caught the mutation.")

print("\nR30-T030 checks completed successfully.")