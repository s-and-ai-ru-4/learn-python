"""Serialization.

@see: https://www.learnpython.org/en/Serialization

Python provides built-in JSON libraries to encode and decode JSON.
"""

import json
import pytest


def test_json():
    """JSON serialization."""

    # There are two basic formats for JSON data. Either in a string or the object data-structure.
    # The object data-structure, in Python, consists of lists and dictionaries nested inside each
    # other. The object data-structure allows one to use python methods (for lists and dictionaries)
    # to add, list, search and remove elements from the data-structure. The String format is mainly
    # used to pass the data into another program or load into a data-structure.

    person_dictionary = {'first_name': 'John', 'last_name': 'Smith', 'age': 42}
    assert person_dictionary['first_name'] == 'John'
    assert person_dictionary['age'] == 42

    json_string = '{"first_name": "John", "last_name": "Smith", "age": 42}'

    # To load JSON back to a data structure, use the "loads" method. This method takes a string
    # and turns it back into the json object data-structure:
    person_parsed_dictionary = json.loads(json_string)

    assert person_parsed_dictionary == person_dictionary
    assert person_parsed_dictionary['first_name'] == 'John'
    assert person_parsed_dictionary['age'] == 42

    # To encode a data structure to JSON, use the "dumps" method. This method takes an object and
    # returns a String:
    encoded_person_string = json.dumps(person_dictionary)

    assert encoded_person_string == json_string


def test_json_error_paths():
    """Test invalid JSON parsing/dumping, missing keys, and valid calls afterwards."""
    person = {'first_name': 'John', 'last_name': 'Smith', 'age': 42}
    before = dict(person)

    # Empty or truncated JSON triggers JSONDecodeError in json.loads (line 28).
    with pytest.raises(json.JSONDecodeError) as err_empty:
        json.loads('')
    assert (err_empty.value.lineno, err_empty.value.colno) == (1, 1)

    with pytest.raises(json.JSONDecodeError) as err_open:
        json.loads('{')
    assert (err_open.value.lineno, err_open.value.colno) == (1, 2)

    # Non-JSON types such as a set trigger TypeError in json.dumps (line 36).
    with pytest.raises(TypeError):
        json.dumps({1})

    # Missing key lookup via .get() returns None and leaves existing data unchanged.
    assert person.get('middle_name') is None
    assert person == before

    # Valid JSON encoding/decoding still succeeds afterwards.
    neighbor = {'first_name': 'Jane', 'last_name': 'Doe', 'age': 30}
    neighbor_text = '{"first_name": "Jane", "last_name": "Doe", "age": 30}'
    assert json.dumps(neighbor) == neighbor_text
    assert json.loads(neighbor_text) == neighbor
    assert json.loads(json.dumps(person)) == person
