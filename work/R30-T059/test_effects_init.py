"""
Tests for src/modules/sound_package/effects/__init__.py.
Inputs and expected outputs are literal and hand-calculated.
Every assertion cites the source line establishing the precondition.
"""
import importlib
import sys
import src.modules.sound_package.effects as effects_pkg


class TestEffectsInit:
    """Verify __init__.py behavior for smallest valid and ordinary inputs."""

    def test_smallest_valid_input_package_import(self):
        """Smallest valid input: importing the empty __init__.py registers the package."""
        # INPUT (literal): module name "src.modules.sound_package.effects"
        module_name = "src.modules.sound_package.effects"

        # ACT
        mod = importlib.import_module(module_name)

        # ASSERT — cite source line establishing precondition
        assert mod is effects_pkg, (
            "importlib.import_module should return the same package object; "
            "precondition: src/modules/sound_package/effects/__init__.py (empty file, 0 lines)"
        )
        assert module_name in sys.modules, (
            "package must be registered in sys.modules after import; "
            "precondition: src/modules/sound_package/effects/__init__.py (package marker)"
        )

    def test_ordinary_input_package_attributes(self):
        """Ordinary input: empty __init__.py sets standard package metadata and no __all__."""
        # EXPECTED OUTPUT (hand-calculated from empty __init__.py)
        expected_package = "src.modules.sound_package.effects"
        expected_doc = None
        expected_has_all = False

        # ACT
        actual_package = effects_pkg.__package__
        actual_doc = effects_pkg.__doc__
        actual_has_all = hasattr(effects_pkg, "__all__")

        # ASSERT
        assert actual_package == expected_package, (
            f"__package__ should equal {expected_package!r}; "
            "precondition: src/modules/sound_package/effects/__init__.py (empty package init)"
        )
        assert actual_doc is expected_doc, (
            "__doc__ should be None for empty __init__.py; "
            "precondition: src/modules/sound_package/effects/__init__.py (no module docstring)"
        )
        assert actual_has_all is expected_has_all, (
            "__all__ should not be defined in empty __init__.py; "
            "precondition: src/modules/sound_package/effects/__init__.py (no __all__ assignment)"
        )
