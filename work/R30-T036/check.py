"""Run focused checks for R30-T036 (test_packages.py)."""

import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]
MODULES_DIR = ROOT / 'src' / 'modules'
TARGET = MODULES_DIR / 'test_packages.py'
OUT_FILE = Path(__file__).resolve().parent / 'results.json'


def main():
    venv_py = ROOT / 'venv' / 'bin' / 'python'
    py = str(venv_py) if venv_py.exists() else sys.executable

    if str(MODULES_DIR) not in sys.path:
        sys.path.insert(0, str(MODULES_DIR))

    spec = importlib.util.spec_from_file_location('test_packages', str(TARGET))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    mod.test_packages()
    mod.test_more_effects()
    echo_res = mod.check_same(
        (mod.sound_package.effects.echo.echo_function, mod.echo.echo_function, mod.echo_function),
        'Do echo effect',
    )
    rev_res = mod.check_same(
        (
            mod.sound_package.effects.reverse.reverse_function,
            mod.reverse.reverse_function,
            mod.reverse_function,
        ),
        'Do reverse effect',
    )

    cmd = [py, '-m', 'pytest', '-v', 'src/modules/test_packages.py']
    res = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True, check=False)
    if res.returncode != 0:
        sys.stderr.write(res.stdout + res.stderr)
        sys.exit(res.returncode)

    match = re.search(r'(\d+)\s+passed', res.stdout)
    passed = int(match.group(1)) if match else 0
    assert passed > 0

    pytest_ver = subprocess.check_output(
        [py, '-m', 'pytest', '--version'], cwd=str(ROOT), text=True
    ).strip()
    data = {
        'command': ' '.join(cmd),
        'passed': passed,
        'echo': {'expected': ['Do echo effect'] * 3, 'actual': echo_res},
        'reverse': {'expected': ['Do reverse effect'] * 3, 'actual': rev_res},
        'python': sys.version.split()[0],
        'pytest': pytest_ver,
    }
    OUT_FILE.write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')
    print(f'R30-T036 passed ({passed} tests)')


if __name__ == '__main__':
    main()
