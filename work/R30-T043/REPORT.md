# R30-T043 Reference-Comparison Report (`src/standard_libraries/test_re.py`)

- **Status:** PASS (2 native tests, 24 oracle comparisons)
- **Python:** `3.15.2`
- **Native check:** `/opt/homebrew/opt/python@3.15/bin/python3.15 -c "import importlib.util; spec=importlib.util.spec_from_file_location('test_re','src/standard_libraries/test_re.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); m.test_re(); m.test_re_reference_comparison()"`

## Independent Oracle Comparison Table

| # | Operation | Input | Expected (Oracle) | Actual | Pass |
| --- | --- | --- | --- | --- | --- |
| 1 | `re.findall(r'\bf[a-z]*', text)` | `which foot or hand fell fastest` | `['foot', 'fell', 'fastest']` | `['foot', 'fell', 'fastest']` | YES |
| 2 | `re.findall(r'\bf[a-z]*', text)` | `five fast frogs found food` | `['five', 'fast', 'frogs', 'found', 'food']` | `['five', 'fast', 'frogs', 'found', 'food']` | YES |
| 3 | `re.findall(r'\bf[a-z]*', text)` | `` | `[]` | `[]` | YES |
| 4 | `re.findall(r'\bf[a-z]*', text)` | `no matches here` | `[]` | `[]` | YES |
| 5 | `re.findall(r'\bf[a-z]*', text)` | `f` | `['f']` | `['f']` | YES |
| 6 | `re.findall(r'\bf[a-z]*', text)` | `f fa fun` | `['f', 'fa', 'fun']` | `['f', 'fa', 'fun']` | YES |
| 7 | `re.findall(r'\bf[a-z]*', text)` | `after before` | `[]` | `[]` | YES |
| 8 | `re.findall(r'\bf[a-z]*', text)` | `foo123 bar_f` | `['foo']` | `['foo']` | YES |
| 9 | `re.findall(r'\bf[a-z]*', text)` | `fox, frog! fish.` | `['fox', 'frog', 'fish']` | `['fox', 'frog', 'fish']` | YES |
| 10 | `re.findall(r'\bf[a-z]*', text)` | `Foolish fox` | `['fox']` | `['fox']` | YES |
| 11 | `re.sub(r'(\b[a-z]+) \1', r'\1', text)` | `cat in the the hat` | `cat in the hat` | `cat in the hat` | YES |
| 12 | `re.sub(r'(\b[a-z]+) \1', r'\1', text)` | `dog on the the mat` | `dog on the mat` | `dog on the mat` | YES |
| 13 | `re.sub(r'(\b[a-z]+) \1', r'\1', text)` | `no duplicate words here` | `no duplicate words here` | `no duplicate words here` | YES |
| 14 | `re.sub(r'(\b[a-z]+) \1', r'\1', text)` | `go go now` | `go now` | `go now` | YES |
| 15 | `re.sub(r'(\b[a-z]+) \1', r'\1', text)` | `a a b b` | `a b` | `a b` | YES |
| 16 | `re.sub(r'(\b[a-z]+) \1', r'\1', text)` | `the the the` | `the the` | `the the` | YES |
| 17 | `re.sub(r'(\b[a-z]+) \1', r'\1', text)` | `The The hat` | `The The hat` | `The The hat` | YES |
| 18 | `re.sub(r'(\b[a-z]+) \1', r'\1', text)` | `one two two three` | `one two three` | `one two three` | YES |
| 19 | `str.replace('too', 'two')` | `tea for too` | `tea for two` | `tea for two` | YES |
| 20 | `str.replace('too', 'two')` | `too many too soon` | `two many two soon` | `two many two soon` | YES |
| 21 | `str.replace('too', 'two')` | `nothing to change` | `nothing to change` | `nothing to change` | YES |
| 22 | `str.replace('too', 'two')` | `` | `` | `` | YES |
| 23 | `str.replace('too', 'two')` | `toot` | `twot` | `twot` | YES |
| 24 | `str.replace('foo', 'baz')` | `foo bar foo` | `baz bar baz` | `baz bar baz` | YES |
