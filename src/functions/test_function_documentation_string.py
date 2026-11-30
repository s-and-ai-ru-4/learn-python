"""Documentation Strings.

@see: https://docs.python.org/3/tutorial/controlflow.html#documentation-strings

Here are some conventions about the content and formatting of documentation strings.

The first line should always be a short, concise summary of the object’s purpose. For brevity,
it should not explicitly state the object’s name or type, since these are available by other means
(except if the name happens to be a verb describing a function’s operation). This line should begin
with a capital letter and end with a period.

If there are more lines in the documentation string, the second line should be blank, visually
separating the summary from the rest of the description. The following lines should be one or more
paragraphs describing the object’s calling conventions, its side effects, etc.
"""


def do_nothing():
    """Do nothing, but document it.

    No, really, it doesn't do anything.
    """
    pass


def say_hello():
    """Say hello to the user."""
    return "hello"


def test_function_documentation_string():
    """Test documentation string."""

    # The Python parser does not strip indentation from multi-line string literals in Python, so
    # tools that process documentation have to strip indentation if desired. This is done using the
    # following convention. The first non-blank line after the first line of the string determines
    # the amount of indentation for the entire documentation string. (We can’t use the first line
    # since it is generally adjacent to the string’s opening quotes so its indentation is not
    # apparent in the string literal.) Whitespace “equivalent” to this indentation is then stripped
    # from the start of all lines of the string. Lines that are indented less should not occur, but
    # if they occur all their leading whitespace should be stripped. Equivalence of whitespace
    # should be tested after expansion of tabs (to 8 spaces, normally).

    assert do_nothing.__doc__ == """Do nothing, but document it.

    No, really, it doesn't do anything.
    """

    # --- Worked example: docstring as a first-class attribute ---
    #
    # STEP 1 (Input): Define a function with a single-line docstring.
    #   say_hello() has the docstring: "Say hello to the user."
    #
    # STEP 2 (State transition): Python's parser encounters the string
    #   literal immediately after `def say_hello():` and binds it to
    #   say_hello.__doc__. This is the decisive state transition —
    #   a bare string literal becomes a function attribute.
    #
    # STEP 3 (Output): Accessing say_hello.__doc__ returns that string.

    # Anchor assertion (original behavior — preserved)
    # Precondition: lines 18-22, do_nothing's multi-line docstring is set at definition time
    assert do_nothing.__doc__ == """Do nothing, but document it.

    No, really, it doesn't do anything.
    """

    # Neighboring input: single-line docstring
    # Precondition: say_hello (defined above) has docstring set at line defining it
    # Expected output: independently calculated — the exact string between the triple quotes
    assert say_hello.__doc__ == "Say hello to the user."

    # Verify the function itself still works (not just the docstring)
    assert say_hello() == "hello"

    # Verify type: __doc__ is always a str (or None if absent)
    assert isinstance(say_hello.__doc__, str)
