"""Data Compression.

@see: https://docs.python.org/3/tutorial/stdlib.html#data-compression

Common data archiving and compression formats are directly supported by modules including: zlib,
gzip, bz2, lzma, zipfile and tarfile.

Supported boundary contract for `test_zlib` (lines 16-28):
- Valid interior: bytes-like payloads such as the 41-byte source anchor
  `b'witch which has which witches wrist watch'` and its 42-byte neighbor
  `b'witch which has which witches wrist watch!'`.
- Valid boundaries: empty bytes `b''` (length 0), single-byte `b'a'` (length 1), and
  documented compression levels `-1` (default), `0` (store), and `9` (best).
- Explicitly unsupported boundaries: non-bytes `str` input to `zlib.compress` (`TypeError`),
  corrupted non-zlib bytes to `zlib.decompress` (`zlib.error`), and out-of-range compression
  level `10` to `zlib.compress` (`zlib.error`).
"""

import zlib


def test_zlib():
    """zlib."""
    string = b'witch which has which witches wrist watch'
    assert len(string) == 41

    zlib_compressed_string = zlib.compress(string)
    assert len(zlib_compressed_string) == 37

    zlib_decompressed_string = zlib.decompress(zlib_compressed_string)
    assert zlib_decompressed_string == b'witch which has which witches wrist watch'

    assert zlib.crc32(string) == 226805979


def test_zlib_boundaries():
    """Verify valid interior, valid boundary, and explicitly unsupported zlib inputs."""
    # Neighboring supported input (42 bytes, independently verified).
    neighbor = b'witch which has which witches wrist watch!'
    assert len(neighbor) == 42
    neighbor_compressed = zlib.compress(neighbor)
    assert len(neighbor_compressed) == 38
    assert zlib.decompress(neighbor_compressed) == neighbor
    assert zlib.crc32(neighbor) == 2405920839

    # Valid boundary: empty bytes payload (length 0).
    empty = b''
    empty_compressed = zlib.compress(empty)
    assert len(empty_compressed) == 8
    assert zlib.decompress(empty_compressed) == b''
    assert zlib.crc32(empty) == 0

    # Valid boundary: single-byte payload (length 1).
    single = b'a'
    single_compressed = zlib.compress(single)
    assert len(single_compressed) == 9
    assert zlib.decompress(single_compressed) == b'a'
    assert zlib.crc32(single) == 3904355907

    # Valid compression level boundaries: -1 (default), 0 (no compression), 9 (max).
    for level in (-1, 0, 9):
        compressed_lvl = zlib.compress(neighbor, level=level)
        assert zlib.decompress(compressed_lvl) == neighbor

    # Explicitly unsupported: str instead of bytes-like raises TypeError.
    type_error_raised = False
    try:
        zlib.compress('witch')
    except TypeError:
        type_error_raised = True
    assert type_error_raised

    # Explicitly unsupported: corrupted bytes raises zlib.error.
    corrupt_error_raised = False
    try:
        zlib.decompress(b'not-a-valid-zlib-stream')
    except zlib.error:
        corrupt_error_raised = True
    assert corrupt_error_raised

    # Explicitly unsupported: compression level outside [-1, 9] raises zlib.error.
    level_error_raised = False
    try:
        zlib.compress(b'abc', level=10)
    except zlib.error:
        level_error_raised = True
    assert level_error_raised
