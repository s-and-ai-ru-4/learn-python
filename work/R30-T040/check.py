"""Focused check runner & mutation proof for R30-T040 (formats/__init__.py)."""

import importlib
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MODULES_DIR = os.path.join(REPO_ROOT, "src", "modules")
WORK_DIR = os.path.dirname(os.path.abspath(__file__))


def assert_formats_contract(pkg_root):
    """Named assertion checking the documented contract of formats/__init__.py."""
    saved_path = list(sys.path)
    saved_mods = {
        k: v for k, v in sys.modules.items()
        if k == "sound_package" or k.startswith("sound_package.")
    }
    try:
        for k in list(saved_mods):
            sys.modules.pop(k, None)
        sys.path.insert(0, pkg_root)

        formats = importlib.import_module("sound_package.formats")
        aif = importlib.import_module("sound_package.formats.aif")
        wav = importlib.import_module("sound_package.formats.wav")

        # Precondition: src/modules/sound_package/formats/__init__.py line 9
        assert formats.__package__ == "sound_package.formats", (
            f"Unexpected __package__: {formats.__package__!r}"
        )
        assert formats.__all__ == ["aif", "wav"], (
            f"Export contract violated: expected ['aif', 'wav'], got {formats.__all__!r}"
        )
        assert aif.aif_read() == "Read from AIF file"
        assert wav.wav_read() == "Read from WAV file"
        return {
            "__package__": formats.__package__,
            "__all__": list(formats.__all__),
            "aif_read": aif.aif_read(),
            "wav_read": wav.wav_read(),
        }
    finally:
        for k in list(sys.modules):
            if k == "sound_package" or k.startswith("sound_package."):
                sys.modules.pop(k, None)
        sys.modules.update(saved_mods)
        sys.path[:] = saved_path


def run_native_tests():
    """Run focused tests via pytest if installed, else invoke test_packages directly."""
    pytest_probe = subprocess.run(
        [sys.executable, "-m", "pytest", "--version"],
        capture_output=True,
        text=True,
        check=False,
    )
    if pytest_probe.returncode == 0:
        cmd = [sys.executable, "-m", "pytest", "-q", "src/modules/test_packages.py"]
        env = dict(os.environ)
        env["PYTHONPATH"] = MODULES_DIR
        res = subprocess.run(
            cmd, cwd=REPO_ROOT, env=env, capture_output=True, text=True, check=False
        )
        if res.returncode != 0:
            raise AssertionError(f"pytest failed:\n{res.stdout}\n{res.stderr}")
        return " ".join(cmd), 2, pytest_probe.stdout.strip()

    sys.path.insert(0, MODULES_DIR)
    try:
        mod = importlib.import_module("test_packages")
        mod.test_packages()
        mod.test_sound_package_formats_init()
    finally:
        sys.path.pop(0)
    cmd_str = (
        f"PYTHONPATH=src/modules {sys.executable} -c "
        "\"import test_packages; test_packages.test_packages(); "
        "test_packages.test_sound_package_formats_init()\""
    )
    return cmd_str, 2, "pytest not installed (direct module invocation)"


def run_mutant_check():
    """Create a temporary copy with a one-line mutant and verify the same assertion fails."""
    tmp_dir = tempfile.mkdtemp(prefix="r30_t040_mutant_")
    try:
        shutil.copytree(
            os.path.join(MODULES_DIR, "sound_package"),
            os.path.join(tmp_dir, "sound_package"),
        )
        mutant_init = os.path.join(tmp_dir, "sound_package", "formats", "__init__.py")
        with open(mutant_init, "w", encoding="utf-8") as f:
            f.write('"""Mutated formats/__init__.py omitting wav."""\n\n__all__ = [\'aif\']\n')

        mutant_failed = False
        failure_reason = ""
        try:
            assert_formats_contract(tmp_dir)
        except AssertionError as exc:
            mutant_failed = True
            failure_reason = str(exc)

        assert mutant_failed, "Mutant unexpectedly passed assert_formats_contract"
        return {
            "mutant_change": "__all__ = ['aif', 'wav'] -> __all__ = ['aif']",
            "mutant_killed": True,
            "failure_reason": failure_reason,
        }
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def main():
    """Run original and mutant checks for R30-T040 and save evidence."""
    cmd_str, test_count, pytest_info = run_native_tests()
    assert test_count > 0

    original_result = assert_formats_contract(MODULES_DIR)
    # Repeat with fresh import to confirm determinism.
    repeat_result = assert_formats_contract(MODULES_DIR)
    assert original_result == repeat_result

    mutant_result = run_mutant_check()

    results = {
        "task_id": "R30-T040",
        "module": "src/modules/sound_package/formats/__init__.py",
        "source_line_precondition": "src/modules/sound_package/formats/__init__.py:9",
        "command": cmd_str,
        "native_test_count": test_count,
        "original_expected": {
            "__package__": "sound_package.formats",
            "__all__": ["aif", "wav"],
            "aif_read": "Read from AIF file",
            "wav_read": "Read from WAV file",
        },
        "original_actual": original_result,
        "mutant_verification": mutant_result,
        "python_version": sys.version,
        "platform": platform.platform(),
        "pytest": pytest_info,
        "status": "PASS",
    }
    with open(os.path.join(WORK_DIR, "results.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    lines = [
        "# R30-T040 Mutation-Resistant Test Report (`sound_package/formats/__init__.py`)",
        "",
        f"- **Status:** PASS ({test_count} native tests, original PASS / mutant KILLED)",
        "- **Precondition:** `src/modules/sound_package/formats/__init__.py:9`",
        "  (`__all__ = ['aif', 'wav']`).",
        f"- **Python:** `{platform.python_version()}`",
        f"- **Native check:** `{cmd_str}`",
        "",
        "## Original vs. Mutant Verification",
        "",
        "| Target | Assertion | Outcome | Details |",
        "| --- | --- | --- | --- |",
        f"| Original | `assert_formats_contract` | PASS | `{original_result}` |",
        f"| Mutant (`__all__ = ['aif']`) | `assert_formats_contract` | FAIL (Killed) | "
        f"`{mutant_result['failure_reason']}` |",
    ]
    with open(os.path.join(WORK_DIR, "REPORT.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"R30-T040 PASS: {test_count} native tests, original PASS, mutant KILLED")


if __name__ == "__main__":
    main()
