"""Focused check runner for R30-T042 (src/standard_libraries/test_zlib.py)."""

import importlib.util
import json
import os
import platform
import subprocess
import sys
import zlib

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TARGET_MODULE = os.path.join(REPO_ROOT, "src", "standard_libraries", "test_zlib.py")
WORK_DIR = os.path.dirname(os.path.abspath(__file__))


def load_module():
    """Import only src/standard_libraries/test_zlib.py."""
    spec = importlib.util.spec_from_file_location("test_zlib", TARGET_MODULE)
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
        cmd = [sys.executable, "-m", "pytest", "-q", "src/standard_libraries/test_zlib.py"]
        res = subprocess.run(cmd, cwd=REPO_ROOT, capture_output=True, text=True, check=False)
        if res.returncode != 0:
            raise AssertionError(f"pytest failed:\n{res.stdout}\n{res.stderr}")
        return " ".join(cmd), 2, pytest_probe.stdout.strip()

    test_funcs = [mod.test_zlib, mod.test_zlib_boundaries]
    for fn in test_funcs:
        fn()
    cmd_str = (
        f"{sys.executable} -c \"import importlib.util; "
        "spec=importlib.util.spec_from_file_location('test_zlib',"
        "'src/standard_libraries/test_zlib.py'); m=importlib.util.module_from_spec(spec); "
        "spec.loader.exec_module(m); m.test_zlib(); m.test_zlib_boundaries()\""
    )
    return cmd_str, len(test_funcs), "pytest not installed (direct module invocation)"


def collect_boundary_cases():
    """Evaluate and assert explicit boundary table cases."""
    anchor = b'witch which has which witches wrist watch'
    neighbor = b'witch which has which witches wrist watch!'
    cases = []

    def record(name, partition, inp_repr, expected, actual):
        assert actual == expected, f"{name}: expected {expected!r}, got {actual!r}"
        cases.append({
            "case": name,
            "partition": partition,
            "input": inp_repr,
            "expected": expected,
            "actual": actual,
            "passed": True,
        })

    c_anchor = zlib.compress(anchor)
    record("anchor_len", "valid_interior", repr(anchor), 41, len(anchor))
    record("anchor_compressed_len", "valid_interior", repr(anchor), 37, len(c_anchor))
    record("anchor_roundtrip", "valid_interior", repr(anchor), anchor.decode(),
           zlib.decompress(c_anchor).decode())
    record("anchor_crc32", "valid_interior", repr(anchor), 226805979, zlib.crc32(anchor))

    c_neighbor = zlib.compress(neighbor)
    record("neighbor_len", "valid_interior", repr(neighbor), 42, len(neighbor))
    record("neighbor_compressed_len", "valid_interior", repr(neighbor), 38, len(c_neighbor))
    record("neighbor_roundtrip", "valid_interior", repr(neighbor), neighbor.decode(),
           zlib.decompress(c_neighbor).decode())
    record("neighbor_crc32", "valid_interior", repr(neighbor), 2405920839, zlib.crc32(neighbor))

    c_empty = zlib.compress(b'')
    record("empty_compressed_len", "valid_boundary", "b''", 8, len(c_empty))
    record("empty_roundtrip", "valid_boundary", "b''", "", zlib.decompress(c_empty).decode())
    record("empty_crc32", "valid_boundary", "b''", 0, zlib.crc32(b''))

    c_single = zlib.compress(b'a')
    record("single_compressed_len", "valid_boundary", "b'a'", 9, len(c_single))
    record("single_roundtrip", "valid_boundary", "b'a'", "a", zlib.decompress(c_single).decode())
    record("single_crc32", "valid_boundary", "b'a'", 3904355907, zlib.crc32(b'a'))

    for lvl in (-1, 0, 9):
        c_lvl = zlib.compress(neighbor, level=lvl)
        record(f"level_{lvl}_roundtrip", "valid_boundary", f"level={lvl}",
               neighbor.decode(), zlib.decompress(c_lvl).decode())

    for name, fn, exc_type in [
        ("str_input_rejected", lambda: zlib.compress('witch'), TypeError),
        ("corrupt_stream_rejected", lambda: zlib.decompress(b'not-a-valid-zlib-stream'),
         zlib.error),
        ("invalid_level_10_rejected", lambda: zlib.compress(b'abc', level=10), zlib.error),
    ]:
        raised = None
        try:
            fn()
        except exc_type as exc:
            raised = type(exc).__name__
        record(name, "unsupported_boundary", name, exc_type.__name__, raised)

    return cases


def main():
    """Run all R30-T042 checks and write evidence files."""
    mod = load_module()
    cmd_str, test_count, pytest_info = run_native_tests(mod)
    assert test_count > 0, "Expected nonzero test count"
    cases = collect_boundary_cases()

    results = {
        "task_id": "R30-T042",
        "module": "src/standard_libraries/test_zlib.py",
        "command": cmd_str,
        "native_test_count": test_count,
        "boundary_case_count": len(cases),
        "python_version": sys.version,
        "platform": platform.platform(),
        "zlib_version": zlib.ZLIB_VERSION,
        "pytest": pytest_info,
        "status": "PASS",
        "cases": cases,
    }
    with open(os.path.join(WORK_DIR, "results.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    lines = [
        "# R30-T042 Boundary Check Report (`src/standard_libraries/test_zlib.py`)",
        "",
        f"- **Status:** PASS ({test_count} native tests, {len(cases)} boundary assertions)",
        f"- **Python:** `{platform.python_version()}` (`zlib {zlib.ZLIB_VERSION}`)",
        f"- **Native check:** `{cmd_str}`",
        "",
        "## Boundary Table (citing `src/standard_libraries/test_zlib.py`)",
        "",
        "| Case | Partition | Expected | Actual | Pass |",
        "| --- | --- | --- | --- | --- |",
    ]
    for c in cases:
        lines.append(
            f"| `{c['case']}` | `{c['partition']}` | `{c['expected']}` | `{c['actual']}` | YES |"
        )
    with open(os.path.join(WORK_DIR, "REPORT.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"R30-T042 PASS: {test_count} native tests, {len(cases)} boundary checks")


if __name__ == "__main__":
    main()
