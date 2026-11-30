"""
Regression tests for src/functions/test_function_annotations.py.
Inputs and expected outputs are literal and hand-calculated.
Every assertion cites the source line establishing the precondition.
"""
from src.functions.test_function_annotations import breakfast, test_function_annotations


class TestFunctionAnnotationsRegression:
    """Lock down __annotations__ anchor, neighboring input, and repeated-run invariant."""

    def test_anchor_annotations_dict(self):
        """Anchor: breakfast.__annotations__ matches documented mapping."""
        expected = {"eggs": str, "ham": str, "return": str}
        assert breakfast.__annotations__ == expected, (
            f"breakfast.__annotations__ should equal {expected}; "
            "precondition: test_function_annotations.py line 16 def breakfast(...) signature"
        )
        # Existing test function also passes (line 24-27)
        assert test_function_annotations() is None

    def test_neighboring_default_eggs(self):
        """Neighboring supported input: breakfast('spam') uses default eggs='eggs'."""
        # INPUT (literal): ham='spam', eggs omitted (defaults to 'eggs')
        # EXPECTED OUTPUT (hand-calculated): 'spam' + ' and ' + 'eggs' == 'spam and eggs'
        expected = "spam and eggs"
        actual = breakfast("spam")

        assert actual == expected, (
            f"breakfast('spam') should return {expected!r}, got {actual!r}; "
            "precondition: test_function_annotations.py line 21 return ham + ' and ' + eggs"
        )

    def test_repeated_runs_invariant(self):
        """Repeated runs with fresh equivalent inputs yield the same result and preserve __annotations__."""
        first = breakfast(str("spam"))
        second = breakfast(str("spam"))
        explicit = breakfast(str("spam"), str("eggs"))

        assert first == "spam and eggs"
        assert second == "spam and eggs"
        assert first == second == explicit
        assert breakfast.__annotations__ == {"eggs": str, "ham": str, "return": str}
