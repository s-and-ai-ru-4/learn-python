import sys
import pytest

print("Python version:", sys.version)
print("Running generator tests...")

result = pytest.main(["-v", "src/additions/test_generators.py"])

if result != 0:
    sys.exit(result)

print("All generator tests passed!")
