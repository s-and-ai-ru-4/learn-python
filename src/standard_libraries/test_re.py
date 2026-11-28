"""String Pattern Matching.

@see: https://docs.python.org/3/tutorial/stdlib.html#string-pattern-matching

The re module provides regular expression tools for advanced string processing.
For complex matching and manipulation, regular expressions offer succinct, optimized solutions.

Representative reference result:
- On `'which foot or hand fell fastest'`, `re.findall(r'\bf[a-z]*', text)` extracts every
  word-boundary token starting with `'f'` followed by lowercase ASCII letters, yielding
  `['foot', 'fell', 'fastest']`, matching an independent character-scanning oracle.
"""

import re


def test_re():
    """String Pattern Matching"""

    assert re.findall(r'\bf[a-z]*', 'which foot or hand fell fastest') == [
        'foot',
        'fell',
        'fastest'
    ]

    assert re.sub(r'(\b[a-z]+) \1', r'\1', 'cat in the the hat') == 'cat in the hat'

    # When only simple capabilities are needed, string methods are preferred because they are
    # easier to read and debug:
    assert 'tea for too'.replace('too', 'two') == 'tea for two'


def _oracle_f_words(text):
    """Independent non-regex oracle for `re.findall(r'\bf[a-z]*', text)` on ASCII words."""
    results = []
    idx = 0
    length = len(text)
    while idx < length:
        is_start = idx == 0 or not (text[idx - 1].isalnum() or text[idx - 1] == '_')
        if is_start and text[idx] == 'f':
            end = idx + 1
            while end < length and 'a' <= text[end] <= 'z':
                end += 1
            results.append(text[idx:end])
            idx = end
        else:
            idx += 1
    return results


def _oracle_dedup_words(text):
    """Independent non-regex oracle for `re.sub(r'(\b[a-z]+) \1', r'\1', text)`."""
    tokens = text.split(' ')
    output = []
    idx = 0
    while idx < len(tokens):
        tok = tokens[idx]
        is_lower_word = bool(tok) and all('a' <= ch <= 'z' for ch in tok)
        if is_lower_word and idx + 1 < len(tokens) and tokens[idx + 1] == tok:
            output.append(tok)
            idx += 2
        else:
            output.append(tok)
            idx += 1
    return ' '.join(output)


def test_re_reference_comparison():
    """Cross-check test_re operations against independent non-regex oracles."""
    f_word_cases = [
        ('which foot or hand fell fastest', ['foot', 'fell', 'fastest']),
        ('five fast frogs found food', ['five', 'fast', 'frogs', 'found', 'food']),
        ('', []),
        ('no matches here', []),
        ('f', ['f']),
        ('f fa fun', ['f', 'fa', 'fun']),
        ('after before', []),
        ('foo123 bar_f', ['foo']),
        ('fox, frog! fish.', ['fox', 'frog', 'fish']),
        ('Foolish fox', ['fox']),
    ]
    for text, expected in f_word_cases:
        actual = re.findall(r'\bf[a-z]*', text)
        oracle = _oracle_f_words(text)
        assert actual == expected
        assert actual == oracle
        assert re.findall(r'\bf[a-z]*', str(text)) == expected

    dedup_cases = [
        ('cat in the the hat', 'cat in the hat'),
        ('dog on the the mat', 'dog on the mat'),
        ('no duplicate words here', 'no duplicate words here'),
        ('go go now', 'go now'),
        ('a a b b', 'a b'),
        ('the the the', 'the the'),
        ('The The hat', 'The The hat'),
        ('one two two three', 'one two three'),
    ]
    for text, expected in dedup_cases:
        actual = re.sub(r'(\b[a-z]+) \1', r'\1', text)
        oracle = _oracle_dedup_words(text)
        assert actual == expected
        assert actual == oracle

    replace_cases = [
        ('tea for too', 'too', 'two', 'tea for two'),
        ('too many too soon', 'too', 'two', 'two many two soon'),
        ('nothing to change', 'too', 'two', 'nothing to change'),
        ('', 'too', 'two', ''),
        ('toot', 'too', 'two', 'twot'),
        ('foo bar foo', 'foo', 'baz', 'baz bar baz'),
    ]
    for text, old, new, expected in replace_cases:
        assert text.replace(old, new) == expected
