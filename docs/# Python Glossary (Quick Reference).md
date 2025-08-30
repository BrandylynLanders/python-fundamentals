# Python Glossary (Quick Reference)

- `len(obj)` – length of strings, lists, tuples, dicts (keys), sets.
- `dict` – key/value mapping, e.g., `{"name": "Alice", "age": 30}`.
- `tuple` – ordered, immutable sequence: `(1, 2, 3)`.
- `zip(a, b)` – pairs items from iterables: `list(zip([1,2],[3,4])) -> [(1,3),(2,4)]`.
- `enumerate(seq, start=0)` – index + item loop.
- `range(n)` – 0..n-1 sequence for loops.
- `list.append(x)`, `list.pop()`.
- `dict.keys()`, `dict.values()`, `dict.items()`.
- Set ops: `a | b` (union), `a & b` (intersection), `a - b` (diff).
- F-strings: `f"Hi {name}"`.
- File IO: `open(path).read()`, `with open(...) as f:`.
- Exceptions: `try: ... except ValueError: ...`.

# Python Glossary (Beginner-Friendly)

This is a simple dictionary of Python words and tools, explained in plain English.

---

## Data Types (Kinds of Information)

- **string (`str`)** → Text. Written in quotes.  
  Example: `"Hello"` or `'Python'`

- **integer (`int`)** → Whole numbers.  
  Example: `7`, `42`, `-10`

- **float (`float`)** → Decimal numbers.  
  Example: `3.14`, `2.0`

- **boolean (`bool`)** → True/False values.  
  Example: `True`, `False`

- **list (`list`)** → A group of items you can change.  
  Example: `[1, 2, 3]` or `["apple", "banana"]`

- **tuple (`tuple`)** → A group of items you **cannot** change.  
  Example: `(1, 2, 3)`

- **dictionary (`dict`)** → A “word and definition” style pairing (key → value).  
  Example: `{"name": "Alice", "age": 30}`

- **set (`set`)** → A group of unique items (no duplicates).  
  Example: `{1, 2, 3}`

---

## Built-in Functions (Little Helpers)

- **`print()`** → Shows something on the screen.  
  Example: `print("Hello")`

- **`input()`** → Lets the user type something in.  
  Example: `name = input("What is your name? ")`

- **`len()`** → Counts how many things are in something.  
  Example: `len("Python")` → `6`

- **`type()`** → Tells you what type of thing it is.  
  Example: `type(42)` → `<class 'int'>`

- **`range()`** → Makes a list of numbers (often for loops).  
  Example: `range(5)` → `0, 1, 2, 3, 4`

- **`zip()`** → Combines two lists together.  
  Example: `zip([1,2], ["a","b"])` → `(1,"a"), (2,"b")`

- **`enumerate()`** → Loops through a list but also gives you the position (index).  
  Example:  
  ```python
  for i, item in enumerate(["a","b"]):
      print(i, item)