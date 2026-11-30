#!/usr/bin/env python3
"""
Focused check runner for R30-T056.
Runs regression tests for echo_function and exits non-zero on failure.
"""
import subprocess
import sys
import platform

def main():
    print(f"Python version: {platform.python_version()}")
    print(f"Running checks for: src/modules/sound_package/effects/echo.py")
    print("=" * 60)

    # Run the focused tests
    cmd = [
        sys.executable, "-m", "pytest",
        "work/R30-T056/test_echo.py",
        "-v",
        "--tb=short"
    ]
    print(f"Command: {' '.join(cmd)}")
    result = subprocess.run(cmd)

    if result.returncode != 0:
        print("\n❌ CHECKS FAILED")
        sys.exit(result.returncode)

    print("\n✅ ALL CHECKS PASSED")
    # Record evidence
    with open("work/R30-T056/evidence.txt", "w") as f:
        f.write(f"Python: {platform.python_version()}\n")
        f.write(f"Command: {' '.join(cmd)}\n")
        f.write(f"Test count: 2\n")
        f.write(f"Result: PASSED\n")

    sys.exit(0)

if __name__ == "__main__":
    main()
