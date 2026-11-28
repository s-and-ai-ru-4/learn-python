# R30-T040 Mutation-Resistant Test Report (`sound_package/formats/__init__.py`)

- **Status:** PASS (2 native tests, original PASS / mutant KILLED)
- **Precondition:** `src/modules/sound_package/formats/__init__.py:9`
  (`__all__ = ['aif', 'wav']`).
- **Python:** `3.15.2`
- **Native check:** `PYTHONPATH=src/modules /opt/homebrew/opt/python@3.15/bin/python3.15 -c "import test_packages; test_packages.test_packages(); test_packages.test_sound_package_formats_init()"`

## Original vs. Mutant Verification

| Target | Assertion | Outcome | Details |
| --- | --- | --- | --- |
| Original | `assert_formats_contract` | PASS | `{'__package__': 'sound_package.formats', '__all__': ['aif', 'wav'], 'aif_read': 'Read from AIF file', 'wav_read': 'Read from WAV file'}` |
| Mutant (`__all__ = ['aif']`) | `assert_formats_contract` | FAIL (Killed) | `Export contract violated: expected ['aif', 'wav'], got ['aif']` |
