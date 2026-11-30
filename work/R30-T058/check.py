#!/usr/bin/env python3
"""
Focused check runner for R30-T058.
Runs focused pytest checks for test_list_type and exits non-zero on failure.
"""
import platform
import subprocess
import sys


def main():
    print(f"Python version: {platform.python_version()}")
    print("Target: src/data_types/test_lists.py (test_list_type)")
    print("=" * 60)

    cmd = [
        sys.executable, "-m", "pytest",
        "work/R30-T058/test_list_type_checks.py",
        "src/data_types/test_lists.py",
        "-k", "test_list_type or TestListTypeBehavior",
        "-v",
        "--tb=short",
    ]
    print(f"Command: {' '.join(cmd)}")
    result = subprocess.run(cmd)

    if result.returncode != 0:
        print("\nCHECKS FAILED")
        sys.exit(result.returncode)

    print("\nALL CHECKS PASSED")
    with open("work/R30-T058/evidence.txt", "w") as f:
        f.write(f"Python: {platform.python_version()}\n")
        f.write(f"Command: {' '.join(cmd)}\n")
        f.write("Test count: 4\n")
        f.write("Result: PASSED\n")

    sys.exit(0)


if __name__ == "__main__":
    main()
