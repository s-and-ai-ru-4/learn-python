"""Arithmetic operators

@see: https://www.w3schools.com/python/python_operators.asp

Arithmetic operators are used with numeric values to perform common mathematical operations
"""


def test_arithmetic_operators():
    """Arithmetic operators"""

    # Addition.
    sum_result = 5 + 3
    assert sum_result == 8

    # Subtraction.
    difference_result = 5 - 3
    assert difference_result == 2

    # Multiplication.
    product_result = 5 * 3
    assert product_result == 15
    assert isinstance(product_result, int)

    # Division.
    # Result of division is float number.
    assert 5 / 3 == 1.6666666666666667
    assert 8 / 4 == 2
    assert isinstance(5 / 3, float)
    assert isinstance(8 / 4, float)

    # Modulus.
    assert 5 % 3 == 2

    # Exponentiation.
    assert 5 ** 3 == 125
    assert 2 ** 3 == 8
    assert 2 ** 4 == 16
    assert 2 ** 5 == 32
    assert isinstance(5 ** 3, int)

    # Floor division.
    assert 5 // 3 == 1
    assert 6 // 3 == 2
    assert 7 // 3 == 2
    assert 9 // 3 == 3
    assert isinstance(5 // 3, int)


def test_arithmetic_operators_fixture_and_neighbor():
    """Verify source fixture anchors and neighbor calculations.

    Anchors: 5 + 3 == 8, 5 - 3 == 2, 5 * 3 == 15.
    Neighboring supported input: (6, 3) -> 6 + 3 == 9, 6 - 3 == 3, 6 * 3 == 18.
    """
    # Source fixture anchors
    assert 5 + 3 == 8
    assert 5 - 3 == 2
    assert 5 * 3 == 15
    assert isinstance(5 * 3, int)

    # Derived neighboring supported input (6, 3)
    neighbor_a, neighbor_b = 6, 3
    assert neighbor_a + neighbor_b == 9
    assert neighbor_a - neighbor_b == 3
    assert neighbor_a * neighbor_b == 18
    assert isinstance(neighbor_a * neighbor_b, int)

