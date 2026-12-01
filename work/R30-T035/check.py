"""Run focused checks for R30-T035 (test_class_and_instance_variables.py)."""

import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]
TARGET = ROOT / 'src' / 'classes' / 'test_class_and_instance_variables.py'
OUT_FILE = Path(__file__).resolve().parent / 'results.json'


def main():
    venv_py = ROOT / 'venv' / 'bin' / 'python'
    py = str(venv_py) if venv_py.exists() else sys.executable

    spec = importlib.util.spec_from_file_location('test_class_and_instance_variables', str(TARGET))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    run_a = mod.run_dogs()
    run_b = mod.run_dogs()
    other = mod.run_dogs('Rex', 'Max', 'fetch', 'shake')
    run_c = mod.run_dogs()
    assert run_a == run_b == run_c == (
        ('canine', 'Fido'),
        ('canine', 'Buddy'),
        ['roll over'],
        ['play dead'],
    )
    assert other == (('canine', 'Rex'), ('canine', 'Max'), ['fetch'], ['shake'])
    mod.test_class_and_instance_variables()
    mod.test_dogs_repeat()

    cmd = [py, '-m', 'pytest', '-v', 'src/classes/test_class_and_instance_variables.py']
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
        'dependencies': 'none (pure Python)',
        'anchor': list(run_a),
        'neighbor': list(other),
        'post_neighbor_anchor': list(run_c),
        'python': sys.version.split()[0],
        'pytest': pytest_ver,
    }
    OUT_FILE.write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')
    print(f'R30-T035 passed ({passed} tests)')


if __name__ == '__main__':
    main()
