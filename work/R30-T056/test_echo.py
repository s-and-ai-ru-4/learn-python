"""
Tests for echo_function — written BEFORE any refactoring.
Inputs and expected outputs are hand-calculated literals.
"""
import pytest
from src.modules.sound_package.effects.echo import echo_function


class TestEchoFunction:
    """Regression tests locking down echo_function behavior."""

    def test_smallest_valid_input(self):
        """Smallest valid input for echo_function (no-arg call)."""
        # INPUT: echo_function accepts zero arguments, so the smallest
        # (and only) valid invocation is with no arguments at all.

        # EXPECTED OUTPUT (hand-calculated):
        # Line 6 of echo.py: return 'Do echo effect'
        # The function unconditionally returns the string literal 'Do echo effect'.
        expected = "Do echo effect"

        # ACT
        result = echo_function()

        # ASSERT — cite the source line that establishes this behavior
        assert result == expected, (
            "echo_function() should return 'Do echo effect'; "
            "precondition: echo.py line 6 — return statement unconditionally "
            "returns the string literal 'Do echo effect'"
        )

    def test_ordinary_input(self):
        """Ordinary/typical invocation of echo_function."""
        # INPUT: echo_function takes no arguments; a typical call is echo_function().

        # EXPECTED OUTPUT (hand-calculated):
        # Line 4: def echo_function() — no parameters, so no input processing.
        # Line 6: return 'Do echo effect' — always returns this exact string.
        # The return type is str.
        expected = "Do echo effect"

        # ACT
        result = echo_function()

        # ASSERT — verify both value and type, citing source lines
        assert result == expected, (
            "echo_function() should return 'Do echo effect'; "
            "precondition: echo.py line 6 — return 'Do echo effect'"
        )
        assert isinstance(result, str), (
            "echo_function() should return a str; "
            "precondition: echo.py line 6 — returns a string literal"
        )
