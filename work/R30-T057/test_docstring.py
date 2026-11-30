"""
Tests for test_function_documentation_string — executable worked example.
Inputs and expected outputs are hand-calculated literals.
Every assertion names the source line establishing the precondition.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src', 'functions'))

from test_function_documentation_string import do_nothing, say_hello


class TestDocstringBehavior:
    """Verify __doc__ binding for original and neighboring input."""

    def test_anchor_multiline_docstring(self):
        """Anchor: do_nothing.__doc__ matches the multi-line docstring."""
        # INPUT: do_nothing() — zero-arg function with multi-line docstring
        # EXPECTED: hand-calculated from lines 19-22 of the source file
        # (Python 3.13+ strips common leading indentation from docstrings)
        expected = (
            "Do nothing, but document it.\n\n"
            "No, really, it doesn't do anything.\n"
        )
        result = do_nothing.__doc__

        assert result == expected, (
            f"do_nothing.__doc__ should match the multi-line docstring; "
            f"precondition: lines 19-22 of test_function_documentation_string.py — "
            f"the triple-quoted string after def do_nothing(): is bound as __doc__"
        )

    def test_neighboring_single_line_docstring(self):
        """Neighboring input: say_hello.__doc__ matches single-line docstring."""
        # INPUT: say_hello() — function with a single-line docstring
        # EXPECTED: hand-calculated — the exact text between triple quotes
        expected = "Say hello to the user."

        result = say_hello.__doc__

        assert result == expected, (
            f"say_hello.__doc__ should be 'Say hello to the user.'; "
            f"precondition: say_hello's def line (line 26-27) — Python binds the first "
            f"string literal after the function header as __doc__"
        )

    def test_neighboring_function_return_value(self):
        """Verify say_hello's return value is independent of its docstring."""
        assert say_hello() == "hello", (
            "say_hello() should return 'hello'; "
            "precondition: line 28 — the return statement in say_hello"
        )

    def test_docstring_type_is_str(self):
        """__doc__ is always a str when a docstring is present."""
        assert isinstance(do_nothing.__doc__, str), (
            "do_nothing.__doc__ should be a str; "
            "precondition: lines 19-22 — a docstring literal is always type str"
        )
        assert isinstance(say_hello.__doc__, str), (
            "say_hello.__doc__ should be a str; "
            "precondition: line 27 — a docstring literal is always type str"
        )
