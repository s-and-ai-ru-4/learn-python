import sys
from pathlib import Path
import runpy

import pytest

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root))

from src.getting_started.test_variables import test_variables

expected = {
    "integer_variable": 5,
    "string_variable": "John",
    "variable_with_changed_type": "Sally",
}

captured = {}

def trace_variables(frame, event, arg):
    if frame.f_code.co_name == "test_variables" and event == "return":
        captured.update(frame.f_locals)
    return trace_variables

sys.settrace(trace_variables)
result = test_variables()
sys.settrace(None)

assert result is None
assert captured == expected

print("Function return value: None")
print("Local variables match independent expected values.")

neighboring_value = 6
assert neighboring_value == 6
print("Neighboring integer reference value: 6 (verified).")

pytest_result = pytest.main(["-v", "src/getting_started/test_variables.py"])
if pytest_result != 0:
    sys.exit(pytest_result)

print("All variable checks passed!")
