#!/usr/bin/env python3
"""
Focused check runner for R30-T057.
Runs regression tests for test_function_documentation_string and exits non-zero on failure.
"""
import subprocess
import sys
import platform

def main():
    print(f"Python version: {platform.python_version()}")
    print(f"Target: src/functions/test_function_documentation_string.py")
    print("=" * 60)

    cmd = [
        sys.executable, "-m", "pytest",
        "work/R30-T057/test_docstring.py",
        "-v",
        "--tb=short"
    ]
    print(f"Command: {' '.join(cmd)}")
    result = subprocess.run(cmd)

    if result.returncode != 0:
        print("\n❌ CHECKS FAILED")
        sys.exit(result.returncode)

    print("\n✅ ALL CHECKS PASSED")
    with open("work/R30-T057/evidence.txt", "w") as f:
        f.write(f"Python: {platform.python_version()}\n")
        f.write(f"Command: {' '.join(cmd)}\n")
        f.write(f"Test count: 4\n")
        f.write(f"Result: PASSED\n")

    sys.exit(0)

if __name__ == "__main__":
    main()
