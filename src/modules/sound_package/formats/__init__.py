"""Audio format submodules for `sound_package.formats`.

Protected package contract (see `src/modules/test_packages.py:11-15`):
- Marks `sound_package.formats` as a regular Python package.
- Explicitly exports both supported format submodules (`aif`, `wav`) via `__all__`
  without import-time I/O or global state mutation.
"""

__all__ = ['aif', 'wav']
