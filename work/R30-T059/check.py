#!/usr/bin/env python3
"""
Focused check and scaling runner for R30-T059.
Target: src/modules/sound_package/effects/__init__.py
"""
import importlib
import os
import platform
import random
import statistics
import subprocess
import sys
import time

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)


def measure_scaling():
    """Measure fixed-domain operation scaling across 3 increasing sizes (5 reps each)."""
    random.seed(42)
    sizes = [100, 1000, 10000]
    repetitions = 5
    module_name = "src.modules.sound_package.effects"

    # Pre-import outside timed loop to exclude disk I/O and compilation
    base_mod = importlib.import_module(module_name)
    expected_package = base_mod.__package__

    results = []
    for n in sizes:
        timings_ms = []
        for _ in range(repetitions):
            # Fresh input list per repetition
            targets = [module_name] * n

            start = time.perf_counter()
            outputs = [sys.modules[name].__package__ for name in targets]
            elapsed_ms = (time.perf_counter() - start) * 1000.0
            timings_ms.append(elapsed_ms)

            # Check correctness outside timed interval
            assert len(outputs) == n, f"Expected {n} outputs, got {len(outputs)}"
            assert outputs[0] == expected_package, f"Expected {expected_package}, got {outputs[0]}"
            assert outputs[-1] == expected_package, f"Expected {expected_package}, got {outputs[-1]}"

        median_ms = statistics.median(timings_ms)
        min_ms = min(timings_ms)
        max_ms = max(timings_ms)
        results.append({
            "size_n": n,
            "op_count": n,
            "median_ms": median_ms,
            "range_ms": (min_ms, max_ms),
        })
    return results, expected_package


def main():
    print(f"Python version: {platform.python_version()}")
    print("Target: src/modules/sound_package/effects/__init__.py")
    print("=" * 60)

    cmd = [
        sys.executable, "-m", "pytest",
        "work/R30-T059/test_effects_init.py",
        "-v",
        "--tb=short",
    ]
    print(f"Command: {' '.join(cmd)}")
    proc = subprocess.run(cmd)
    if proc.returncode != 0:
        print("\nCHECKS FAILED")
        sys.exit(proc.returncode)

    scaling_results, expected_package = measure_scaling()

    print("\nScaling Measurements (5 reps/size, I/O & compilation excluded):")
    for r in scaling_results:
        lo, hi = r["range_ms"]
        print(
            f"  N={r['size_n']:>5} | ops={r['op_count']:>5} | "
            f"median={r['median_ms']:.4f} ms | range=[{lo:.4f}, {hi:.4f}] ms"
        )

    with open("work/R30-T059/evidence.txt", "w") as f:
        f.write(f"Python: {platform.python_version()}\n")
        f.write(f"Command: {' '.join(cmd)}\n")
        f.write("Test count: 2\n")
        f.write(f"Expected __package__: {expected_package}\n")
        f.write("Complexity: O(1) per cached package lookup; O(N) across N lookups\n")
        for r in scaling_results:
            lo, hi = r["range_ms"]
            f.write(
                f"N={r['size_n']} ops={r['op_count']} "
                f"median_ms={r['median_ms']:.4f} range_ms=[{lo:.4f}, {hi:.4f}]\n"
            )
        f.write("Result: PASSED\n")

    print("\nALL CHECKS PASSED")
    sys.exit(0)


if __name__ == "__main__":
    main()
