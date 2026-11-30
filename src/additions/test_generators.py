"""Generators.

@see: https://www.learnpython.org/en/Generators

Generators are used to create iterators, but with a different approach. Generators are simple
functions which return an iterable set of items, one at a time, in a special way.

When an iteration over a set of item starts using the for statement, the generator is run. Once the
generator's function code reaches a "yield" statement, the generator yields its execution back to
the for loop, returning a new value from the set. The generator function can generate as many
values (possibly infinite) as it wants, yielding each one in its turn.
"""

import random
from unittest.mock import patch


def lottery():
    """Generator function example.

    Here is a simple example of a generator function which returns random integers.
    This function decides how to generate the random numbers on its own, and executes the yield
    statements one at a time, pausing in between to yield execution back to the main for loop.
    """
    # returns first 3 random numbers between 1 and 10
    # pylint: disable=unused-variable
    for _ in range(3):
        yield random.randint(1, 10)

    # returns a 4th number between 10 and 20
    yield random.randint(10, 20)


def test_generators():
    """Yield statement.

    Supported boundary table:
    Generator output | Minimum | Maximum
    First 3 values   | 1       | 10
    Fourth value     | 10      | 20

    Source contract: lottery() uses randint(1, 10) three times
    and randint(10, 20) once.
    """
    for number_index, random_number in enumerate(lottery()):
        if number_index < 3:
            assert 1 <= random_number <= 10
        else:
            assert 10 <= random_number <= 20


def test_lottery_generates_four_numbers():
    numbers = list(lottery())
    assert len(numbers) == 4


def test_lottery_first_three_numbers_boundaries():
    numbers = list(lottery())
    for number in numbers[:3]:
        assert 1 <= number <= 10


def test_lottery_fourth_number_boundaries():
    number = list(lottery())[3]
    assert 10 <= number <= 20

def test_lottery_exact_boundary_values():
    expected = [1, 10, 10, 20]

    with patch.object(random, "randint", side_effect=expected):
        actual = list(lottery())

    assert actual == expected

def test_lottery_neighboring_supported_values():
    expected = [2, 9, 2, 11]

    with patch.object(random, "randint", side_effect=expected) as mock_randint:
        actual = list(lottery())

    assert actual == expected
    assert mock_randint.call_args_list == [
        ((1, 10),),
        ((1, 10),),
        ((1, 10),),
        ((10, 20),),
    ]