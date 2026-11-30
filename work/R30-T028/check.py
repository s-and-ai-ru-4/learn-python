import sys
from pathlib import Path
import pytest

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root))

from src.operators.test_comparison import test_comparison_operators

print("Running comparison tests...")

result = test_comparison_operators()
assert result is None

print("Function return value verified: None")
print("Original comparison function executed successfully.")

pytest_result = pytest.main(["-v", "src/operators/test_comparison.py"])

if pytest_result != 0:
    sys.exit(pytest_result)

print("All comparison checks passed!")
