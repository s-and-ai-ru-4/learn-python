# R30-T049 Complexity & Measurement Report (`src/data_types/test_tuples.py`)

- **Status:** PASS (2 native tests passed)
- **Precondition:** `src/data_types/test_tuples.py:17` (`test_tuples`)
- **Python:** `3.15.2`
- **Native check:** `pytest src/data_types/test_tuples.py`
- **Input size variable:** `N (number of elements in tuple)`
- **Worst-case complexity claims:**
  - Element access: `O(1) worst-case time (direct pointer array indexing)`
  - Construction: `O(N) worst-case time (linear allocation and copy)`
  - Length lookup: `O(1) worst-case time (cached ob_size field)`
- **Empirical observations:** Per-element random access time remains flat at sub-microsecond scale independent of N. Tuple construction scales linearly with N across 1,000, 10,000, and 100,000 elements.

## Scaling Measurements (5 repetitions per size)

| Size (N) | Access Median (s) | Access Range (s) | Construction Median (s) | Construction Range (s) | Correctness |
| --- | --- | --- | --- | --- | --- |
| 1000 | 0.00000004 | 0.00000004 | 0.00000096 | 0.00000029 | PASS |
| 10000 | 0.00000013 | 0.00000017 | 0.00003883 | 0.00004054 | PASS |
| 100000 | 0.00000008 | 0.00000004 | 0.00042013 | 0.00031208 | PASS |
