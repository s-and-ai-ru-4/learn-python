"""Run focused checks for R30-T038 (test_json.py)."""

import json
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]
OUT_FILE = Path(__file__).resolve().parent / 'results.json'


def main():
    venv_py = ROOT / 'venv' / 'bin' / 'python'
    py = str(venv_py) if venv_py.exists() else sys.executable

    cmd = [py, '-m', 'pytest', '-v', 'src/standard_libraries/test_json.py']
    res = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True, check=False)
    if res.returncode != 0:
        sys.stderr.write(res.stdout + res.stderr)
        sys.exit(res.returncode)

    match = re.search(r'(\d+)\s+passed', res.stdout)
    passed = int(match.group(1)) if match else 0
    assert passed > 0

    err_msg = None
    try:
        json.loads('')
    except json.JSONDecodeError as exc:
        err_msg = str(exc)
    assert err_msg

    neighbor = {'first_name': 'Jane', 'last_name': 'Doe', 'age': 30}
    encoded = json.dumps(neighbor)
    assert json.loads(encoded) == neighbor

    pytest_ver = subprocess.check_output(
        [py, '-m', 'pytest', '--version'], cwd=str(ROOT), text=True
    ).strip()
    data = {
        'command': ' '.join(cmd),
        'passed': passed,
        'empty_json_error': err_msg,
        'neighbor_encoded': encoded,
        'python': sys.version.split()[0],
        'pytest': pytest_ver,
    }
    OUT_FILE.write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')
    print(f'R30-T038 passed ({passed} tests)')


if __name__ == '__main__':
    main()
