"""Comparison operators

@see: https://www.w3schools.com/python/python_operators.asp

Comparison operators are used to compare two values.
"""


def test_comparison_operators():
    """Comparison operators"""

    # Equal.
    number = 5
    assert number == 5

    # Not equal.
    number = 5
    assert number != 3

    # Greater than.
    number = 5
    assert number > 3

    # Less than.
    number = 5
    assert number < 8

    # Greater than or equal to
    number = 5
    assert number >= 5
    assert number >= 4

    # Less than or equal to
    number = 5
    assert number <= 5
    assert number <= 6

def test_comparison_operators_absent_result():
    """Verify the function's valid None result."""
    result = test_comparison_operators()
    assert result is None

    # A normal call must still succeed afterwards.
    assert test_comparison_operators() is None


def test_neighboring_comparison_values():
    """Check comparison results for neighboring value 6."""
    number = 6

    actual = (
        number == 5,
        number != 3,
        number > 3,
        number < 8,
        number >= 5,
        number <= 5,
    )

    expected = (False, True, True, True, True, False)

    assert actual == expected
    