# R30-T045 Repeatability & Isolation Report (`src/modules/fibonacci_module.py`)

- **Status:** PASS (1 native test, repeatability & input isolation verified)
- **Precondition:** `src/modules/fibonacci_module.py:11` (`fibonacci_at_position`)
- **Python:** `3.15.2`
- **Native check:** `PYTHONPATH=src/modules /opt/homebrew/opt/python@3.15/bin/python3.15 -c "import test_modules; test_modules.test_fibonacci_repeatability_and_isolation()"`
- **Observable dependencies:** None (pure function, zero external state)

## Fixture Results

| Index | Expected | Run 1 | Interleaved | Run 2 | Outcome |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | fib(7)=13, fib(20)=6765 | 0 | PASS |
| 1 | 1 | 1 | fib(7)=13, fib(20)=6765 | 1 | PASS |
| 2 | 1 | 1 | fib(7)=13, fib(20)=6765 | 1 | PASS |
| 5 | 5 | 5 | fib(7)=13, fib(20)=6765 | 5 | PASS |
| 10 | 55 | 55 | fib(7)=13, fib(20)=6765 | 55 | PASS |
