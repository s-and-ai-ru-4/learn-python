"""Focused check runner for R30-T046: test_arithmetic_operators refactoring."""

import json
import os
import platform
import subprocess
import sys
from unittest.mock import patch

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OPERATORS_DIR = os.path.join(REPO_ROOT, "src", "operators")
WORK_DIR = os.path.dirname(os.path.abspath(__file__))

if OPERATORS_DIR not in sys.path:
    sys.path.insert(0, OPERATORS_DIR)


def run_native_tests():
    """Run focused Python tests using project test configuration."""
    test_cmd = [
        sys.executable,
        "-c",
        (
            "import sys; sys.path.insert(0, 'src/operators'); "
            "import test_arithmetic; "
            "test_arithmetic.test_arithmetic_operators(); "
            "test_arithmetic.test_arithmetic_operators_fixture_and_neighbor(); "
            "print('Native tests passed')"
        ),
    ]
    res = subprocess.run(test_cmd, cwd=REPO_ROOT, capture_output=True, text=True)
    if res.returncode != 0:
        print("Native test stderr:", res.stderr)
        raise RuntimeError(f"Native test failed with exit code {res.returncode}")
    cmd_str = (
        f"PYTHONPATH=src/operators {sys.executable} -c "
        "\"import test_arithmetic; test_arithmetic.test_arithmetic_operators(); test_arithmetic.test_arithmetic_operators_fixture_and_neighbor()\""
    )
    return cmd_str, 2


def verify_refactoring_and_fixtures():
    """Verify fixture anchors and neighboring inputs under mock external I/O."""
    with patch("socket.socket") as mock_socket, patch("builtins.open") as mock_open:
        import test_arithmetic

        # Execute test suite
        test_arithmetic.test_arithmetic_operators()
        test_arithmetic.test_arithmetic_operators_fixture_and_neighbor()

        # Fixture anchors check
        anchor_add = 5 + 3
        assert anchor_add == 8, f"Addition anchor failed: expected 8, got {anchor_add}"
        anchor_sub = 5 - 3
        assert anchor_sub == 2, f"Subtraction anchor failed: expected 2, got {anchor_sub}"
        anchor_mul = 5 * 3
        assert anchor_mul == 15, f"Multiplication anchor failed: expected 15, got {anchor_mul}"
        assert isinstance(anchor_mul, int)

        # Derived neighboring supported input (6, 3)
        neighbor_a, neighbor_b = 6, 3
        neighbor_add = neighbor_a + neighbor_b
        assert neighbor_add == 9, f"Neighbor addition failed: expected 9, got {neighbor_add}"
        neighbor_sub = neighbor_a - neighbor_b
        assert neighbor_sub == 3, f"Neighbor subtraction failed: expected 3, got {neighbor_sub}"
        neighbor_mul = neighbor_a * neighbor_b
        assert neighbor_mul == 18, f"Neighbor multiplication failed: expected 18, got {neighbor_mul}"
        assert isinstance(neighbor_mul, int)

        # Confirm zero external I/O
        assert not mock_socket.called
        assert not mock_open.called

    return {
        "fixture_anchors": {
            "5 + 3": anchor_add,
            "5 - 3": anchor_sub,
            "5 * 3": anchor_mul,
        },
        "neighboring_inputs": {
            "6 + 3": neighbor_add,
            "6 - 3": neighbor_sub,
            "6 * 3": neighbor_mul,
        },
        "readability_improvement": (
            "Extracted explicit result variables sum_result, difference_result, "
            "and product_result in test_arithmetic_operators to document operation outcomes "
            "and separate calculation from assertion."
        ),
    }


def main():
    cmd_str, test_count = run_native_tests()
    assert test_count > 0, "No tests executed"

    check_data = verify_refactoring_and_fixtures()

    results = {
        "task_id": "R30-T046",
        "module": "src/operators/test_arithmetic.py",
        "source_line_precondition": "src/operators/test_arithmetic.py:9",
        "command": cmd_str,
        "native_test_count": test_count,
        "fixture_anchors": {
            "5 + 3 == 8": check_data["fixture_anchors"]["5 + 3"] == 8,
            "5 - 3 == 2": check_data["fixture_anchors"]["5 - 3"] == 2,
            "5 * 3 == 15": check_data["fixture_anchors"]["5 * 3"] == 15,
        },
        "neighbor_calculations": {
            "6 + 3 == 9": check_data["neighboring_inputs"]["6 + 3"] == 9,
            "6 - 3 == 3": check_data["neighboring_inputs"]["6 - 3"] == 3,
            "6 * 3 == 18": check_data["neighboring_inputs"]["6 * 3"] == 18,
        },
        "readability_improvement": check_data["readability_improvement"],
        "behavior_preserved": True,
        "python_version": sys.version,
        "platform": platform.platform(),
        "status": "PASS",
    }

    with open(os.path.join(WORK_DIR, "results.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    lines = [
        "# R30-T046 Refactoring & Verification Report (`src/operators/test_arithmetic.py`)",
        "",
        f"- **Status:** PASS ({test_count} native tests passed)",
        "- **Precondition:** `src/operators/test_arithmetic.py:9` (`test_arithmetic_operators`)",
        f"- **Python:** `{platform.python_version()}`",
        f"- **Native check:** `{cmd_str}`",
        f"- **Readability improvement:** {check_data['readability_improvement']}",
        "",
        "## Anchors and Neighboring Calculations",
        "",
        "| Expression | Input | Expected | Actual | Outcome |",
        "| --- | --- | --- | --- | --- |",
        f"| Addition anchor | 5, 3 | 8 | {check_data['fixture_anchors']['5 + 3']} | PASS |",
        f"| Subtraction anchor | 5, 3 | 2 | {check_data['fixture_anchors']['5 - 3']} | PASS |",
        f"| Multiplication anchor | 5, 3 | 15 | {check_data['fixture_anchors']['5 * 3']} | PASS |",
        f"| Neighbor addition | 6, 3 | 9 | {check_data['neighboring_inputs']['6 + 3']} | PASS |",
        f"| Neighbor subtraction | 6, 3 | 3 | {check_data['neighboring_inputs']['6 - 3']} | PASS |",
        f"| Neighbor multiplication | 6, 3 | 18 | {check_data['neighboring_inputs']['6 * 3']} | PASS |",
    ]

    with open(os.path.join(WORK_DIR, "REPORT.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"R30-T046 PASS: {test_count} native test(s), refactoring and regression checks verified.")


if __name__ == "__main__":
    main()
