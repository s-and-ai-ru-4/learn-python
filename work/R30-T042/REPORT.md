# R30-T042 Boundary Check Report (`src/standard_libraries/test_zlib.py`)

- **Status:** PASS (2 native tests, 20 boundary assertions)
- **Python:** `3.15.2` (`zlib 1.2.12`)
- **Native check:** `/opt/homebrew/opt/python@3.15/bin/python3.15 -c "import importlib.util; spec=importlib.util.spec_from_file_location('test_zlib','src/standard_libraries/test_zlib.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); m.test_zlib(); m.test_zlib_boundaries()"`

## Boundary Table (citing `src/standard_libraries/test_zlib.py`)

| Case | Partition | Expected | Actual | Pass |
| --- | --- | --- | --- | --- |
| `anchor_len` | `valid_interior` | `41` | `41` | YES |
| `anchor_compressed_len` | `valid_interior` | `37` | `37` | YES |
| `anchor_roundtrip` | `valid_interior` | `witch which has which witches wrist watch` | `witch which has which witches wrist watch` | YES |
| `anchor_crc32` | `valid_interior` | `226805979` | `226805979` | YES |
| `neighbor_len` | `valid_interior` | `42` | `42` | YES |
| `neighbor_compressed_len` | `valid_interior` | `38` | `38` | YES |
| `neighbor_roundtrip` | `valid_interior` | `witch which has which witches wrist watch!` | `witch which has which witches wrist watch!` | YES |
| `neighbor_crc32` | `valid_interior` | `2405920839` | `2405920839` | YES |
| `empty_compressed_len` | `valid_boundary` | `8` | `8` | YES |
| `empty_roundtrip` | `valid_boundary` | `` | `` | YES |
| `empty_crc32` | `valid_boundary` | `0` | `0` | YES |
| `single_compressed_len` | `valid_boundary` | `9` | `9` | YES |
| `single_roundtrip` | `valid_boundary` | `a` | `a` | YES |
| `single_crc32` | `valid_boundary` | `3904355907` | `3904355907` | YES |
| `level_-1_roundtrip` | `valid_boundary` | `witch which has which witches wrist watch!` | `witch which has which witches wrist watch!` | YES |
| `level_0_roundtrip` | `valid_boundary` | `witch which has which witches wrist watch!` | `witch which has which witches wrist watch!` | YES |
| `level_9_roundtrip` | `valid_boundary` | `witch which has which witches wrist watch!` | `witch which has which witches wrist watch!` | YES |
| `str_input_rejected` | `unsupported_boundary` | `TypeError` | `TypeError` | YES |
| `corrupt_stream_rejected` | `unsupported_boundary` | `error` | `error` | YES |
| `invalid_level_10_rejected` | `unsupported_boundary` | `error` | `error` | YES |
