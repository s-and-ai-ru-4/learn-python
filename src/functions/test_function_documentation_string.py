"""Documentation Strings.

@see: https://docs.python.org/3/tutorial/controlflow.html#documentation-strings

Here are some conventions about the content and formatting of documentation strings.

The first line should always be a short, concise summary of the object's purpose. For brevity,
it should not explicitly state the object's name or type, since these are available by other means
(except if the name happens to be a verb describing a function's operation). This line should begin
with a capital letter and end with a period.

If there are more lines in the documentation string, the second line should be blank, visually
separating the summary from the rest of the description. The following lines should be one or more
paragraphs describing the object's calling conventions, its side effects, etc.
"""

import inspect
import random
import sys


def do_nothing():
    """Do nothing, but document it.

    No, really, it doesn't do anything.
    """
    pass


def do_nothing_neighbor():
    """Return None with a two-line docstring.

    Neighboring supported example.
    """
    return None


def test_function_documentation_string():
    """Test documentation string."""

    # Prior to Python 3.13, the parser kept leading indentation on multi-line docstrings.
    # Starting in Python 3.13, CPython strips common leading indentation from docstrings at
    # compile time, so `inspect.cleandoc` produces identical normalized text on all versions.
    if sys.version_info < (3, 13):
        assert do_nothing.__doc__ == """Do nothing, but document it.

    No, really, it doesn't do anything.
    """
    else:
        assert do_nothing.__doc__ == (
            "Do nothing, but document it.\n\nNo, really, it doesn't do anything.\n"
        )

    assert inspect.cleandoc(do_nothing.__doc__) == (
        "Do nothing, but document it.\n\nNo, really, it doesn't do anything."
    )


def test_function_documentation_string_invariants():
    """Verify deterministic docstring preservation and PEP 257 normalization invariants.

    Invariant:
    1. Calling `do_nothing()` returns `None` and never mutates `do_nothing.__doc__`.
    2. `inspect.cleandoc(fn.__doc__)` equals the independently computed indentation-stripped
       summary + body text across 100 seeded valid docstrings on all Python 3 versions.
    Smallest failing example: changing the summary or body line causes `__doc__` and
    `inspect.cleandoc` to diverge from the expected value.
    """
    assert do_nothing() is None
    assert inspect.cleandoc(do_nothing.__doc__) == (
        "Do nothing, but document it.\n\nNo, really, it doesn't do anything."
    )
    assert do_nothing_neighbor() is None
    assert inspect.cleandoc(do_nothing_neighbor.__doc__) == (
        "Return None with a two-line docstring.\n\nNeighboring supported example."
    )

    rng = random.Random(2601010397)
    verbs = ['Return', 'Compute', 'Document', 'Check', 'Hold']
    nouns = ['value', 'result', 'state', 'entry', 'record']
    for idx in range(100):
        indent = ' ' * rng.choice([2, 4, 6, 8])
        summary = f"{rng.choice(verbs)} {rng.choice(nouns)} {idx}."
        body = f"Detail line {idx} for {rng.choice(nouns)}."
        raw_doc = f"{summary}\n\n{indent}{body}\n{indent}"
        expected_clean = f"{summary}\n\n{body}"

        def sample_fn():
            return None

        sample_fn.__doc__ = raw_doc
        assert sample_fn.__doc__ == raw_doc
        assert inspect.cleandoc(sample_fn.__doc__) == expected_clean
        assert sample_fn() is None
        assert sample_fn.__doc__ == raw_doc
