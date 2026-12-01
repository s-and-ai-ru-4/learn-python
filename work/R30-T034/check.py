"""Run focused checks for R30-T034 (test_datetime.py)."""

from datetime import date
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[2]
TARGET = ROOT / 'src' / 'standard_libraries' / 'test_datetime.py'
OUT_FILE = Path(__file__).resolve().parent / 'results.json'


def get_python():
    """Use repo venv Python if present, otherwise current interpreter."""
    venv_py = ROOT / 'venv' / 'bin' / 'python'
    return str(venv_py) if venv_py.exists() else sys.executable


def main():
    py = get_python()

    # Load only test_datetime.py and run test_datetime() with a mocked clock.
    spec = importlib.util.spec_from_file_location('test_datetime', str(TARGET))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    class MockDate(date):
        """Fixed clock replacement for date.today()."""

        @classmethod
        def today(cls):
            return cls(2018, 8, 29)

    with patch.object(mod, 'date', MockDate):
        mod.test_datetime()
    mod.test_date_arithmetic_properties()

    cmd = [py, '-m', 'pytest', '-v', 'src/standard_libraries/test_datetime.py']
    res = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True, check=False)
    if res.returncode != 0:
        sys.stderr.write(res.stdout + res.stderr)
        sys.exit(res.returncode)

    match = re.search(r'(\d+)\s+passed', res.stdout)
    passed = int(match.group(1)) if match else 0
    assert passed > 0

    # Break leap-year handling in a temp copy and confirm pytest catches it.
    with tempfile.TemporaryDirectory() as tmp:
        broken_copy = Path(tmp) / 'test_datetime.py'
        text = TARGET.read_text(encoding='utf-8')
        broken_text = text.replace('calendar.isleap(year)', 'False')
        assert broken_text != text
        broken_copy.write_text(broken_text, encoding='utf-8')
        bad = subprocess.run(
            [py, '-m', 'pytest', '-q', str(broken_copy)],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        assert bad.returncode != 0, 'broken copy unexpectedly passed'

    pytest_ver = subprocess.check_output(
        [py, '-m', 'pytest', '--version'], cwd=str(ROOT), text=True
    ).strip()
    data = {
        'command': ' '.join(cmd),
        'passed': passed,
        'anchor_days': {
            'expected': 19752,
            'actual': (date(2018, 8, 29) - date(1964, 7, 31)).days,
        },
        'neighbor_days': {
            'expected': 19753,
            'actual': (date(2018, 8, 30) - date(1964, 7, 31)).days,
        },
        'broken_copy_failed': True,
        'python': sys.version.split()[0],
        'pytest': pytest_ver,
    }
    OUT_FILE.write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')
    print(f'R30-T034 passed ({passed} tests)')


if __name__ == '__main__':
    main()
