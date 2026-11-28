# R30-T044 Invariant Check Report (`test_function_documentation_string.py`)

- **Status:** PASS (2 native tests, 100 seeded invariant cases)
- **Seed:** `2601010397`
- **Python:** `3.9.6`
- **Native check:** `/Library/Developer/CommandLineTools/usr/bin/python3 -c "import importlib.util; spec=importlib.util.spec_from_file_location('test_doc','src/functions/test_function_documentation_string.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); m.test_function_documentation_string(); m.test_function_documentation_string_invariants()"`
- **Broken-copy verification:** Deliberately mutated docstring raised `AssertionError`.

## Sample Seeded Cases (first 5 of 100)

| Case | Indent | Expected Clean | Actual Clean | Pass |
| --- | --- | --- | --- | --- |
| 0 | 6 | `Hold value 0.\n\nDetail line 0 for result.` | `Hold value 0.\n\nDetail line 0 for result.` | YES |
| 1 | 6 | `Compute result 1.\n\nDetail line 1 for result.` | `Compute result 1.\n\nDetail line 1 for result.` | YES |
| 2 | 8 | `Return result 2.\n\nDetail line 2 for state.` | `Return result 2.\n\nDetail line 2 for state.` | YES |
| 3 | 6 | `Hold entry 3.\n\nDetail line 3 for entry.` | `Hold entry 3.\n\nDetail line 3 for entry.` | YES |
| 4 | 8 | `Document value 4.\n\nDetail line 4 for value.` | `Document value 4.\n\nDetail line 4 for value.` | YES |
