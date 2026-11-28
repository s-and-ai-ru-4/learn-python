"""Focused check runner & complexity experiment for R30-T039 (src/control_flow/test_try.py)."""

import importlib.util
import json
import os
import platform
import random
import statistics
import subprocess
import sys
import time

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TARGET_MODULE = os.path.join(REPO_ROOT, "src", "control_flow", "test_try.py")
WORK_DIR = os.path.dirname(os.path.abspath(__file__))


def load_module():
    """Import only src/control_flow/test_try.py."""
    spec = importlib.util.spec_from_file_location("test_try", TARGET_MODULE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_native_tests(mod):
    """Run focused tests via pytest if installed, else invoke module test functions directly."""
    pytest_probe = subprocess.run(
        [sys.executable, "-m", "pytest", "--version"],
        capture_output=True,
        text=True,
        check=False,
    )
    if pytest_probe.returncode == 0:
        cmd = [sys.executable, "-m", "pytest", "-q", "src/control_flow/test_try.py"]
        res = subprocess.run(cmd, cwd=REPO_ROOT, capture_output=True, text=True, check=False)
        if res.returncode != 0:
            raise AssertionError(f"pytest failed:\n{res.stdout}\n{res.stderr}")
        return " ".join(cmd), 2, pytest_probe.stdout.strip()

    test_funcs = [mod.test_try, mod.test_try_regression]
    for fn in test_funcs:
        fn()
    cmd_str = (
        f"{sys.executable} -c \"import importlib.util; "
        "spec=importlib.util.spec_from_file_location('test_try',"
        "'src/control_flow/test_try.py'); m=importlib.util.module_from_spec(spec); "
        "spec.loader.exec_module(m); m.test_try(); m.test_try_regression()\""
    )
    return cmd_str, len(test_funcs), "pytest not installed (direct module invocation)"


def execute_try_workload(flags):
    """Run N try/except/else/finally blocks; return (caught, clean, finally_count)."""
    caught = 0
    clean = 0
    finally_count = 0
    for should_raise in flags:
        try:
            if should_raise:
                raise NameError("Variable is not defined")
        except NameError:
            caught += 1
        else:
            clean += 1
        finally:
            finally_count += 1
    return caught, clean, finally_count


def main():
    """Run R30-T039 tests and O(N) scaling experiment, saving evidence."""
    mod = load_module()
    cmd_str, test_count, pytest_info = run_native_tests(mod)
    assert test_count > 0

    seed = 2601010397
    sizes = [500, 2000, 8000]
    repetitions = 5
    measurements = []

    for size in sizes:
        times_us = []
        op_counts = []
        for rep in range(repetitions):
            rng = random.Random(seed + size * 100 + rep)
            flags = [rng.choice([True, False]) for _ in range(size)]
            expected_caught = sum(1 for x in flags if x)
            expected_clean = size - expected_caught

            t0 = time.perf_counter_ns()
            caught, clean, finally_count = execute_try_workload(flags)
            t1 = time.perf_counter_ns()

            # Check outputs outside the timed interval.
            assert caught == expected_caught
            assert clean == expected_clean
            assert finally_count == size
            times_us.append(round((t1 - t0) / 1000.0, 2))
            op_counts.append(finally_count)

        measurements.append({
            "input_size_N": size,
            "repetitions": repetitions,
            "operation_count": op_counts[0],
            "median_us": round(statistics.median(times_us), 2),
            "min_us": min(times_us),
            "max_us": max(times_us),
            "all_us": times_us,
            "correctness_passed": True,
        })

    # Verify exact linear operation-count scaling (independent of wall-clock speed).
    assert measurements[0]["operation_count"] == 500
    assert measurements[1]["operation_count"] == 2000
    assert measurements[2]["operation_count"] == 8000

    results = {
        "task_id": "R30-T039",
        "module": "src/control_flow/test_try.py",
        "command": cmd_str,
        "native_test_count": test_count,
        "seed": seed,
        "input_size_variable": "N (number of sequential try/except/else/finally evaluations)",
        "complexity_claim": "O(1) for fixed test_try(); O(N) worst-case and observed over N blocks",
        "measurements": measurements,
        "python_version": sys.version,
        "platform": platform.platform(),
        "pytest": pytest_info,
        "status": "PASS",
    }
    with open(os.path.join(WORK_DIR, "results.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    lines = [
        "# R30-T039 Complexity Report (`src/control_flow/test_try.py`)",
        "",
        f"- **Status:** PASS ({test_count} native tests, {len(sizes)} sizes x {repetitions} reps)",
        "- **Input size variable:** `N` = number of sequential `try/except/else/finally` blocks.",
        "- **Complexity:** `test_try()` is `O(1)` (4 fixed blocks). Across `N` blocks, worst-case",
        "  and observed operation counts scale strictly linearly `O(N)`.",
        f"- **Python:** `{platform.python_version()}`",
        f"- **Native check:** `{cmd_str}`",
        "",
        "## Scaling Measurements (CPU-only, correctness verified outside timed interval)",
        "",
        "| N | Reps | Operation Count | Median (us) | Range (min..max us) | Correctness |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for m in measurements:
        lines.append(
            f"| {m['input_size_N']} | {m['repetitions']} | {m['operation_count']} "
            f"| {m['median_us']} | {m['min_us']}..{m['max_us']} | PASS |"
        )
    with open(os.path.join(WORK_DIR, "REPORT.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"R30-T039 PASS: {test_count} native tests, sizes={sizes} verified")


if __name__ == "__main__":
    main()
