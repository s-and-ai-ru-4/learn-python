"""Run focused checks for R30-T037 (test_multiple_inheritance.py)."""

import doctest
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]
CLASSES_DIR = ROOT / 'src' / 'classes'
TARGET = CLASSES_DIR / 'test_multiple_inheritance.py'
OUT_FILE = Path(__file__).resolve().parent / 'results.json'


def main():
    venv_py = ROOT / 'venv' / 'bin' / 'python'
    py = str(venv_py) if venv_py.exists() else sys.executable

    if str(CLASSES_DIR) not in sys.path:
        sys.path.insert(0, str(CLASSES_DIR))

    spec = importlib.util.spec_from_file_location('test_multiple_inheritance', str(TARGET))
    mod = importlib.util.module_from_spec(spec)
    sys.modules['test_multiple_inheritance'] = mod
    spec.loader.exec_module(mod)

    mod.test_multiple_inheritance()
    mod.test_mro_example()
    doc_res = doctest.testmod(mod, raise_on_error=True)
    assert doc_res.failed == 0
    assert doc_res.attempted > 0

    cmd = [
        py,
        '-m',
        'pytest',
        '-v',
        '--doctest-modules',
        'src/classes/test_multiple_inheritance.py',
    ]
    res = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True, check=False)
    if res.returncode != 0:
        sys.stderr.write(res.stdout + res.stderr)
        sys.exit(res.returncode)

    match = re.search(r'(\d+)\s+passed', res.stdout)
    passed = int(match.group(1)) if match else 0
    assert passed > 0

    default_cc = mod.CalendarClock()
    custom_cc = mod.CalendarClock()
    custom_cc.date = '12/09/2018'
    custom_cc.time = '11:24 PM'

    mro_names = []
    for cls_item in mod.CalendarClock.__mro__:
        mro_names.append(cls_item.__name__)

    pytest_ver = subprocess.check_output(
        [py, '-m', 'pytest', '--version'], cwd=str(ROOT), text=True
    ).strip()
    data = {
        'command': ' '.join(cmd),
        'passed': passed,
        'doctest_attempted': doc_res.attempted,
        'mro': mro_names,
        'default': {'date': default_cc.get_date(), 'time': default_cc.get_time()},
        'override': {'date': custom_cc.get_date(), 'time': custom_cc.get_time()},
        'python': sys.version.split()[0],
        'pytest': pytest_ver,
    }
    OUT_FILE.write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')
    print(f'R30-T037 passed ({passed} tests)')


if __name__ == '__main__':
    main()
