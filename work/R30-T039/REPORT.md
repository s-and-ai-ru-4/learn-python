# R30-T039 Complexity Report (`src/control_flow/test_try.py`)

- **Status:** PASS (2 native tests, 3 sizes x 5 reps)
- **Input size variable:** `N` = number of sequential `try/except/else/finally` blocks.
- **Complexity:** `test_try()` is `O(1)` (4 fixed blocks). Across `N` blocks, worst-case
  and observed operation counts scale strictly linearly `O(N)`.
- **Python:** `3.15.2`
- **Native check:** `/opt/homebrew/opt/python@3.15/bin/python3.15 -c "import importlib.util; spec=importlib.util.spec_from_file_location('test_try','src/control_flow/test_try.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); m.test_try(); m.test_try_regression()"`

## Scaling Measurements (CPU-only, correctness verified outside timed interval)

| N | Reps | Operation Count | Median (us) | Range (min..max us) | Correctness |
| --- | --- | --- | --- | --- | --- |
| 500 | 5 | 500 | 22.58 | 22.21..24.25 | PASS |
| 2000 | 5 | 2000 | 88.58 | 87.25..92.38 | PASS |
| 8000 | 5 | 8000 | 379.04 | 375.25..391.75 | PASS |
