"""Methods of File Objects

@see: https://docs.python.org/3/tutorial/inputoutput.html#methods-of-file-objects

Reading from a file does not always have to be sequential. There are methods to look for
specific locations in the file, much like flipping to a page in a book.
"""


def test_file_methods():
    """Methods of File Objects.

    Worked Example:
    Demonstrates random access file navigation and sequential reading.
    1. Input: 'src/files/binary_file' containing '0123456789abcdef'.
    2. Decisive state transition:
       Seeking from initial pointer (offset 0) directly to offset 6 repositions the cursor:
       `binary_file.seek(6)` -> returns offset 6.
       Reading 1 byte at this position yields '6' rather than sequential byte '0'.
    3. Final result: Subsequent seek(7) moves cursor to offset 7, reading 1 byte yields '7'.
    """

    multi_line_file = open('src/files/multi_line_file.txt', 'r')
    binary_file = open('src/files/binary_file', 'r')

    # To read a file’s contents, call f.read(size), which reads some quantity of data and returns
    # it as a string (in text mode) or bytes object (in binary mode). size is an optional numeric
    # argument. When size is omitted or negative, the entire contents of the file will be read and
    # returned; it’s your problem if the file is twice as large as your machine’s memory. Otherwise,
    # at most size bytes are read and returned. If the end of the file has been reached, f.read()
    # will return an empty string ('').
    read_data = multi_line_file.read()

    # pylint: disable=duplicate-code
    assert read_data == 'first line\nsecond line\nthird line'

    # To change the file object’s position, use f.seek(offset, from_what). The position is computed
    # from adding offset to a reference point; the reference point is selected by the from_what
    # argument. A from_what value of 0 measures from the beginning of the file, 1 uses the current
    # file position, and 2 uses the end of the file as the reference point. from_what can be omitted
    # and defaults to 0, using the beginning of the file as the reference point.
    assert binary_file.seek(0) == 0  # Go to the 0th byte in the file
    assert binary_file.seek(6) == 6  # Go to the 6th byte in the file

    assert binary_file.read(1) == '6'

    # f.readline() reads a single line from the file; a newline character (\n) is left at the end
    # of the string, and is only omitted on the last line of the file if the file doesn’t end in a
    # newline. This makes the return value unambiguous; if f.readline() returns an empty string,
    # the end of the file has been reached, while a blank line is represented by '\n', a string
    # containing only a single newline.
    multi_line_file.seek(0)

    assert multi_line_file.readline() == 'first line\n'
    assert multi_line_file.readline() == 'second line\n'
    assert multi_line_file.readline() == 'third line'
    assert multi_line_file.readline() == ''

    multi_line_file.close()
    binary_file.close()


def test_file_methods_worked_example():
    """Execute the worked example and verify decisive seek transition and neighbor input.

    Anchors:
    - multi_line read_data == 'first line\\nsecond line\\nthird line'
    - binary_file.seek(0) == 0
    - binary_file.seek(6) == 6 -> read(1) == '6'

    Neighboring supported input:
    - binary_file.seek(7) == 7 -> read(1) == '7'
    """
    with open('src/files/multi_line_file.txt', 'r', encoding='utf-8') as multi_file, \
         open('src/files/binary_file', 'r', encoding='utf-8') as bin_file:

        # 1. Source anchor: multi-line entire content read
        read_data = multi_file.read()
        assert read_data == 'first line\nsecond line\nthird line'

        # 2. Source anchor: seek(0) reset
        assert bin_file.seek(0) == 0

        # 3. Decisive state transition: seek(6) repositions file pointer directly
        assert bin_file.seek(6) == 6
        assert bin_file.read(1) == '6'

        # 4. Neighboring supported input: seek(7) repositions to index 7
        assert bin_file.seek(7) == 7
        assert bin_file.read(1) == '7'

