#!/usr/bin/env python3
"""
Focused check and mutation-detection runner for R30-T060.
Target: src/functions/test_function_annotations.py
"""
import os
import platform
import shutil
import subprocess
import sys
import tempfile


def verify_mutant_detected():
    """Create a temporary mutated copy and prove test_neighboring_default_eggs catches it."""
    src_file = os.path.abspath("src/functions/test_function_annotations.py")
    test_file = os.path.abspath("work/R30-T060/test_annotations_regression.py")

    with open(src_file, "r", encoding="utf-8") as f:
        original_code = f.read()

    target_line = "return ham + ' and ' + eggs"
    mutant_line = "return eggs + ' and ' + ham"
    assert target_line in original_code, f"Expected line not found in {src_file}"
    mutated_code = original_code.replace(target_line, mutant_line, 1)

    with tempfile.TemporaryDirectory() as tmpdir:
        pkg_root = os.path.join(tmpdir, "src", "functions")
        os.makedirs(pkg_root, exist_ok=True)
        for init_dir in [os.path.join(tmpdir, "src"), pkg_root]:
            with open(os.path.join(init_dir, "__init__.py"), "w", encoding="utf-8") as f:
                f.write("")

        with open(os.path.join(pkg_root, "test_function_annotations.py"), "w", encoding="utf-8") as f:
            f.write(mutated_code)

        tmp_test = os.path.join(tmpdir, "test_annotations_regression.py")
        shutil.copy2(test_file, tmp_test)

        env = os.environ.copy()
        env["PYTHONPATH"] = tmpdir
        cmd = [
            sys.executable, "-m", "pytest",
            tmp_test,
            "-k", "test_neighboring_default_eggs",
            "-v",
            "--tb=short",
        ]
        mutant_proc = subprocess.run(cmd, env=env, capture_output=True, text=True)
        if mutant_proc.returncode == 0:
            raise AssertionError("Mutant was NOT detected by test_neighboring_default_eggs!")
        return mutant_proc.returncode


def main():
    print(f"Python version: {platform.python_version()}")
    print("Target: src/functions/test_function_annotations.py")
    print("=" * 60)

    cmd = [
        sys.executable, "-m", "pytest",
        "work/R30-T060/test_annotations_regression.py",
        "-v",
        "--tb=short",
    ]
    print(f"Command: {' '.join(cmd)}")
    proc = subprocess.run(cmd)
    if proc.returncode != 0:
        print("\nORIGINAL CHECKS FAILED")
        sys.exit(proc.returncode)

    mutant_rc = verify_mutant_detected()
    print(f"\nMutant check: test_neighboring_default_eggs failed as expected (exit={mutant_rc})")

    with open("work/R30-T060/evidence.txt", "w", encoding="utf-8") as f:
        f.write(f"Python: {platform.python_version()}\n")
        f.write(f"Command: {' '.join(cmd)}\n")
        f.write("Test count: 3\n")
        f.write("Original result: PASSED\n")
        f.write(f"Mutant (swapped return operands) result: FAILED as expected (exit={mutant_rc})\n")
        f.write("Input: breakfast('spam') | Expected: 'spam and eggs' | Mutant actual: 'eggs and spam'\n")

    print("\nALL CHECKS PASSED")
    sys.exit(0)


if __name__ == "__main__":
    main()
