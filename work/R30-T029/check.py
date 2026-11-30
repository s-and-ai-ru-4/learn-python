from pathlib import Path
import statistics
import sys
import time

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.classes.test_class_and_instance_variables import (
    test_class_and_instance_variables,
)

# Check correctness outside the timed measurements.
assert test_class_and_instance_variables() is None

sizes = (100, 500, 1000)
repetitions = 5

print(f"Python version: {sys.version.split()[0]}")
print(f"Pytest version: {pytest.__version__}")
print("Each measurement uses fresh objects created by the test function.")

for size in sizes:
    samples = []

    for _ in range(repetitions):
        start = time.perf_counter()

        for _ in range(size):
            test_class_and_instance_variables()

        elapsed = time.perf_counter() - start
        samples.append(elapsed)

    # Verify correctness again outside the timed interval.
    assert test_class_and_instance_variables() is None

    median = statistics.median(samples)
    print(
        f"n={size}: median={median:.6f}s, "
        f"range={min(samples):.6f}s–{max(samples):.6f}s"
    )

print("\nRunning focused pytest check...")
exit_code = pytest.main([
    "-v",
    str(ROOT / "src/classes/test_class_and_instance_variables.py"),
])

sys.exit(exit_code)