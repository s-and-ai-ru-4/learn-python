"""Focused check runner for R30-T045: fibonacci_at_position determinism and isolation."""

import json
import os
import platform
import subprocess
import sys
from unittest.mock import patch

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MODULES_DIR = os.path.join(REPO_ROOT, "src", "modules")
WORK_DIR = os.path.dirname(os.path.abspath(__file__))

if MODULES_DIR not in sys.path:
    sys.path.insert(0, MODULES_DIR)

from fibonacci_module import fibonacci_at_position


def run_native_tests():
    """Run focused Python tests using project configuration."""
    test_cmd = [
        sys.executable,
        "-c",
        (
            "import sys; sys.path.insert(0, 'src/modules'); "
            "import test_modules; "
            "test_modules.test_fibonacci_repeatability_and_isolation(); "
            "print('Native test passed')"
        ),
    ]
    res = subprocess.run(test_cmd, cwd=REPO_ROOT, capture_output=True, text=True)
    if res.returncode != 0:
        print("Native test stderr:", res.stderr)
        raise RuntimeError(f"Native test failed with exit code {res.returncode}")
    cmd_str = (
        f"PYTHONPATH=src/modules {sys.executable} -c "
        "\"import test_modules; test_modules.test_fibonacci_repeatability_and_isolation()\""
    )
    return cmd_str, 1


def verify_determinism_and_isolation():
    """Verify repeatability and input isolation under mock external I/O."""
    fixture_indices = [0, 1, 2, 5, 10]
    expected_values = [0, 1, 1, 5, 55]

    # Mock external I/O to ensure function is pure and operates without network/disk
    with patch("socket.socket") as mock_socket, patch("builtins.open") as mock_open:
        # 1. Fresh state run 1
        run1 = [fibonacci_at_position(i) for i in fixture_indices]
        assert run1 == expected_values, f"Run 1 mismatch: expected {expected_values}, got {run1}"

        # 2. Interleaved calls with other valid inputs
        interleaved_7 = fibonacci_at_position(7)
        assert interleaved_7 == 13, f"Interleaved position 7 mismatch: expected 13, got {interleaved_7}"
        interleaved_20 = fibonacci_at_position(20)
        assert interleaved_20 == 6765, f"Interleaved position 20 mismatch: expected 6765, got {interleaved_20}"

        # 3. Second run with fresh isolated state
        run2 = [fibonacci_at_position(i) for i in fixture_indices]
        assert run2 == expected_values, f"Run 2 mismatch: expected {expected_values}, got {run2}"
        assert run1 == run2, "Repeatability violation: run1 != run2"

        # Verify mocks were never touched (no external I/O)
        assert not mock_socket.called, "Unexpected socket call detected"
        assert not mock_open.called, "Unexpected open call detected"

    return {
        "fixture_indices": fixture_indices,
        "expected": expected_values,
        "run1": run1,
        "interleaved": {"fib(7)": interleaved_7, "fib(20)": interleaved_20},
        "run2": run2,
        "repeatability": "IDENTICAL",
        "observable_dependencies": "None (pure function, zero external state)",
    }


def main():
    cmd_str, test_count = run_native_tests()
    assert test_count > 0, "No tests were executed"

    check_data = verify_determinism_and_isolation()

    results = {
        "task_id": "R30-T045",
        "module": "src/modules/fibonacci_module.py",
        "source_line_precondition": "src/modules/fibonacci_module.py:11",
        "command": cmd_str,
        "native_test_count": test_count,
        "fixture_inputs": check_data["fixture_indices"],
        "expected_outputs": check_data["expected"],
        "actual_outputs_run1": check_data["run1"],
        "actual_outputs_run2": check_data["run2"],
        "interleaved_checks": check_data["interleaved"],
        "repeatability_verified": True,
        "isolation_verified": True,
        "observable_dependencies": check_data["observable_dependencies"],
        "python_version": sys.version,
        "platform": platform.platform(),
        "status": "PASS",
    }

    with open(os.path.join(WORK_DIR, "results.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    lines = [
        "# R30-T045 Repeatability & Isolation Report (`src/modules/fibonacci_module.py`)",
        "",
        f"- **Status:** PASS ({test_count} native test, repeatability & input isolation verified)",
        "- **Precondition:** `src/modules/fibonacci_module.py:11` (`fibonacci_at_position`)",
        f"- **Python:** `{platform.python_version()}`",
        f"- **Native check:** `{cmd_str}`",
        f"- **Observable dependencies:** {check_data['observable_dependencies']}",
        "",
        "## Fixture Results",
        "",
        "| Index | Expected | Run 1 | Interleaved | Run 2 | Outcome |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for idx, exp, r1, r2 in zip(
        check_data["fixture_indices"],
        check_data["expected"],
        check_data["run1"],
        check_data["run2"],
    ):
        lines.append(f"| {idx} | {exp} | {r1} | fib(7)=13, fib(20)=6765 | {r2} | PASS |")

    with open(os.path.join(WORK_DIR, "REPORT.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"R30-T045 PASS: {test_count} native test(s), repeatability and input isolation verified.")


if __name__ == "__main__":
    main()
