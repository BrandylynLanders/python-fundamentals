List and Dictionary Tricks

append() → Add something to the end of a list.
Example:

numbers = [1, 2]
numbers.append(3)
print(numbers)  # [1, 2, 3]


pop() → Remove the last thing from a list.
Example:

numbers = [1, 2, 3]
numbers.pop()
print(numbers)  # [1, 2]


keys() / values() → Look inside a dictionary.
Example:

person = {"name": "Alice", "age": 30}
print(person.keys())   # name, age
print(person.values()) # Alice, 30


in → Check if something exists.
Example: "apple" in ["apple", "banana"] → True

Other Handy Stuff

import → Lets you use extra tools (modules).
Example: import math

f-string → A special way to put variables into text.
Example:

name = "Alice"
print(f"Hello, {name}!")


# (comment) → A note to yourself. Python ignores it.
Example:

# This is a comment
print("Hi")  # <- this runs, the comment is ignored