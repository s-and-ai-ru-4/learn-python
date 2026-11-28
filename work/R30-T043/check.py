"""Focused check runner for R30-T043 (src/standard_libraries/test_re.py)."""

import importlib.util
import json
import os
import platform
import re
import subprocess
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TARGET_MODULE = os.path.join(REPO_ROOT, "src", "standard_libraries", "test_re.py")
WORK_DIR = os.path.dirname(os.path.abspath(__file__))


def load_module():
    """Import only src/standard_libraries/test_re.py."""
    spec = importlib.util.spec_from_file_location("test_re", TARGET_MODULE)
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
        cmd = [sys.executable, "-m", "pytest", "-q", "src/standard_libraries/test_re.py"]
        res = subprocess.run(cmd, cwd=REPO_ROOT, capture_output=True, text=True, check=False)
        if res.returncode != 0:
            raise AssertionError(f"pytest failed:\n{res.stdout}\n{res.stderr}")
        return " ".join(cmd), 2, pytest_probe.stdout.strip()

    test_funcs = [mod.test_re, mod.test_re_reference_comparison]
    for fn in test_funcs:
        fn()
    cmd_str = (
        f"{sys.executable} -c \"import importlib.util; "
        "spec=importlib.util.spec_from_file_location('test_re',"
        "'src/standard_libraries/test_re.py'); m=importlib.util.module_from_spec(spec); "
        "spec.loader.exec_module(m); m.test_re(); m.test_re_reference_comparison()\""
    )
    return cmd_str, len(test_funcs), "pytest not installed (direct module invocation)"


def oracle_replace(text, old, new):
    """Independent slice-based replacement oracle."""
    out = []
    idx = 0
    step = len(old)
    while idx < len(text):
        if text[idx:idx + step] == old:
            out.append(new)
            idx += step
        else:
            out.append(text[idx])
            idx += 1
    return "".join(out)


def main():
    """Run all R30-T043 reference-comparison checks and save evidence."""
    mod = load_module()
    cmd_str, test_count, pytest_info = run_native_tests(mod)
    assert test_count > 0

    records = []

    f_inputs = [
        'which foot or hand fell fastest',
        'five fast frogs found food',
        '',
        'no matches here',
        'f',
        'f fa fun',
        'after before',
        'foo123 bar_f',
        'fox, frog! fish.',
        'Foolish fox',
    ]
    for text in f_inputs:
        expected = mod._oracle_f_words(text)
        actual = re.findall(r'\bf[a-z]*', text)
        repeat = re.findall(r'\bf[a-z]*', str(text))
        assert actual == expected and actual == repeat
        records.append({
            "operation": "re.findall(r'\\bf[a-z]*', text)",
            "input": text,
            "expected": expected,
            "actual": actual,
            "passed": True,
        })

    dedup_inputs = [
        'cat in the the hat',
        'dog on the the mat',
        'no duplicate words here',
        'go go now',
        'a a b b',
        'the the the',
        'The The hat',
        'one two two three',
    ]
    for text in dedup_inputs:
        expected = mod._oracle_dedup_words(text)
        actual = re.sub(r'(\b[a-z]+) \1', r'\1', text)
        repeat = re.sub(r'(\b[a-z]+) \1', r'\1', str(text))
        assert actual == expected and actual == repeat
        records.append({
            "operation": "re.sub(r'(\\b[a-z]+) \\1', r'\\1', text)",
            "input": text,
            "expected": expected,
            "actual": actual,
            "passed": True,
        })

    replace_inputs = [
        ('tea for too', 'too', 'two'),
        ('too many too soon', 'too', 'two'),
        ('nothing to change', 'too', 'two'),
        ('', 'too', 'two'),
        ('toot', 'too', 'two'),
        ('foo bar foo', 'foo', 'baz'),
    ]
    for text, old, new in replace_inputs:
        expected = oracle_replace(text, old, new)
        actual = text.replace(old, new)
        assert actual == expected
        records.append({
            "operation": f"str.replace({old!r}, {new!r})",
            "input": text,
            "expected": expected,
            "actual": actual,
            "passed": True,
        })

    assert len(records) >= 20, "Must enumerate at least 20 small valid inputs"

    results = {
        "task_id": "R30-T043",
        "module": "src/standard_libraries/test_re.py",
        "command": cmd_str,
        "native_test_count": test_count,
        "enumerated_case_count": len(records),
        "python_version": sys.version,
        "platform": platform.platform(),
        "pytest": pytest_info,
        "status": "PASS",
        "cases": records,
    }
    with open(os.path.join(WORK_DIR, "results.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    lines = [
        "# R30-T043 Reference-Comparison Report (`src/standard_libraries/test_re.py`)",
        "",
        f"- **Status:** PASS ({test_count} native tests, {len(records)} oracle comparisons)",
        f"- **Python:** `{platform.python_version()}`",
        f"- **Native check:** `{cmd_str}`",
        "",
        "## Independent Oracle Comparison Table",
        "",
        "| # | Operation | Input | Expected (Oracle) | Actual | Pass |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for idx, rec in enumerate(records, 1):
        lines.append(
            f"| {idx} | `{rec['operation']}` | `{rec['input']}` "
            f"| `{rec['expected']}` | `{rec['actual']}` | YES |"
        )
    with open(os.path.join(WORK_DIR, "REPORT.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"R30-T043 PASS: {test_count} native tests, {len(records)} oracle comparisons")


if __name__ == "__main__":
    main()
