# What is a set in Python?

A set is a built-in collection that stores **unique, hashable items**. Sets are useful when you need to remove duplicates, check whether a value is present, or compare groups of values.

1. A set is **mutable**: items can be added or removed.
2. Set items are **unique**: duplicate values are removed automatically.
3. A set is **unordered**: it does not provide stable positions or indexes.
4. Set items must be hashable. Common examples include strings, numbers, and tuples whose items are all hashable.
5. A set can contain values of different types.
6. Use curly braces with items, or use the `set()` constructor.
7. A set cannot contain a list, dictionary, or another regular set because those values are unhashable.

## Creating sets

### Set with items

```python
numbers = {10, 20, 30, 40}
names = {"Rajesh", "Brijesh", "Umesh"}
mixed = {10, "Python", 8.5, True}

print(numbers)
print(names)
print(mixed)
```

The order shown when printing a set is not guaranteed.

### Duplicate values

Repeated values are stored only once.

```python
values = {1, 2, 2, 3, 3, 3}
print(values)  # {1, 2, 3} (display order may vary)
```

### Empty set

Use `set()` to create an empty set. `{}` creates an empty dictionary, not a set.

```python
empty_set = set()
empty_dictionary = {}

print(type(empty_set))
print(type(empty_dictionary))
```

### Set using the constructor

The `set()` constructor accepts an iterable, such as a list, tuple, or string.

```python
set_from_list = set([1, 2, 2, 3])
set_from_tuple = set((10, 20, 20))
letters = set("hello")

print(set_from_list)
print(set_from_tuple)
print(letters)
```

### Set from a range

```python
numbers = set(range(1, 6))
print(numbers)
```

## Set items must be hashable

Strings, numbers, and tuples containing only hashable items can be set members.

```python
valid_items = {10, "Python", (1, 2)}
print(valid_items)
```

Lists, dictionaries, and regular sets cannot be members. Trying to add one raises `TypeError`.

```python
# invalid_set = {[1, 2, 3]}  # TypeError: unhashable type: 'list'
# invalid_set = {{1, 2}}     # TypeError: unhashable type: 'set'
```

Use a `frozenset` if you need a set-like value to be an item in another set.

```python
groups = {frozenset({1, 2}), frozenset({3, 4})}
print(groups)
```

## Set length and membership

Use `len()` to count the unique items. Use `in` or `not in` to test membership.

```python
fruits = {"apple", "banana", "mango"}

print(len(fruits))
print("banana" in fruits)
print("orange" not in fruits)
```

## Adding items

### `add()`

`add()` adds one item. Adding a value that is already present does not create a duplicate.

```python
colors = {"red", "green"}
colors.add("blue")
colors.add("red")

print(colors)
```

### `update()`

`update()` adds items from one or more iterables.

```python
numbers = {1, 2}
numbers.update([2, 3], (4, 5))

print(numbers)
```

## Removing items

### `remove()`

`remove()` removes an item. If the item is missing, it raises `KeyError`.

```python
colors = {"red", "green", "blue"}
colors.remove("green")
print(colors)

# colors.remove("yellow")  # KeyError
```

### `discard()`

`discard()` removes an item if it exists and does nothing if it is missing.

```python
colors = {"red", "green", "blue"}
colors.discard("green")
colors.discard("yellow")
print(colors)
```

### `pop()`

`pop()` removes and returns an arbitrary item because sets have no defined order. It raises `KeyError` if the set is empty.

```python
numbers = {10, 20, 30}
removed_item = numbers.pop()

print("Removed:", removed_item)
print("Remaining:", numbers)
```

### `clear()`

`clear()` removes all items but leaves an empty set.

```python
numbers = {1, 2, 3}
numbers.clear()
print(numbers)
```

## Iterating over a set

Use a `for` loop to visit each item. The iteration order is not guaranteed.

```python
fruits = {"apple", "banana", "mango"}

for fruit in fruits:
    print(fruit)
```

## Set operations

Suppose two sets represent students enrolled in different courses:

```python
python_students = {"Asha", "Ravi", "Mina"}
sql_students = {"Ravi", "Mina", "Dev"}
```

### Union: items in either set

The `|` operator or `union()` returns all unique items from both sets.

```python
print(python_students | sql_students)
print(python_students.union(sql_students))
```

### Intersection: items in both sets

The `&` operator or `intersection()` returns items shared by the sets.

```python
print(python_students & sql_students)
print(python_students.intersection(sql_students))
```

### Difference: items only in the first set

The `-` operator or `difference()` returns items in the left-hand set that are not in the right-hand set. Reversing the sets can give a different result.

```python
print(python_students - sql_students)
print(sql_students - python_students)
```

### Symmetric difference: items in either, but not both

The `^` operator or `symmetric_difference()` returns items that belong to exactly one of the sets.

```python
print(python_students ^ sql_students)
print(python_students.symmetric_difference(sql_students))
```

### Updating a set with operations

These methods modify the set they are called on:

```python
first = {1, 2, 3}
first.intersection_update({2, 3, 4})
print(first)

first = {1, 2, 3}
first.difference_update({2})
print(first)

first = {1, 2, 3}
first.symmetric_difference_update({3, 4})
print(first)
```

## Comparing sets

Use these methods or operators to compare membership:

```python
small = {1, 2}
large = {1, 2, 3}
other = {4, 5}

print(small.issubset(large))       # True
print(small <= large)              # True
print(large.issuperset(small))     # True
print(large >= small)              # True
print(small.isdisjoint(other))     # True: no items in common
```

## Set comprehension

A set comprehension builds a set from an iterable. Duplicate results are kept only once.

```python
squares = {number ** 2 for number in range(1, 6)}
print(squares)

even_squares = {number ** 2 for number in range(1, 6) if number % 2 == 0}
print(even_squares)
```

## Copying a set

`copy()` makes a shallow copy.

```python
original = {1, 2, 3}
copied = original.copy()
copied.add(4)

print(original)
print(copied)
```

Assigning a set to another variable does not make a copy; both names refer to the same set.

```python
first = {1, 2}
second = first
second.add(3)

print(first)  # {1, 2, 3}
```

## Removing duplicates from a list

Converting a list to a set removes duplicates, but the result does not preserve the original order.

```python
numbers = [3, 1, 2, 1, 3]
unique_numbers = set(numbers)

print(unique_numbers)
```

If you need to remove duplicates while preserving the original order, use `dict.fromkeys()` instead:

```python
numbers = [3, 1, 2, 1, 3]
unique_in_order = list(dict.fromkeys(numbers))

print(unique_in_order)  # [3, 1, 2]
```

## `frozenset`

A `frozenset` is an immutable set: after creation, its items cannot be added or removed. It can be used as a dictionary key or as an item in another set if its contents are hashable.

```python
fixed_numbers = frozenset([1, 2, 2, 3])
print(fixed_numbers)
print(2 in fixed_numbers)

locations = {
    frozenset({"Ahmedabad", "India"}): "Office",
}
print(locations[frozenset({"Ahmedabad", "India"})])

# fixed_numbers.add(4)  # AttributeError: 'frozenset' object has no attribute 'add'
```

## Set and list

| Feature | Set | List |
|---|---|---|
| Syntax | `{1, 2, 3}` or `set()` | `[1, 2, 3]` |
| Mutability | Mutable | Mutable |
| Duplicate values | Not stored more than once | Allowed |
| Order | Unordered; no stable positions | Ordered |
| Indexing and slicing | Not supported | Supported |
| Membership check | Designed for membership testing | Supported |
| Items | Must be hashable | Can be any objects |
| Common use | Uniqueness and set comparisons | Keeping an ordered sequence |

## Common mistakes

```python
empty_set = set()       # Correct: empty set
empty_dictionary = {}   # Empty dictionary, not a set

single_item_set = {5}   # Set with one item
not_a_set = {}          # Empty dictionary

values = {10, 20, 30}
# print(values[0])      # TypeError: sets do not support indexing
```

## When to use a set

- Use a set to keep unique values.
- Use `in` to check membership.
- Use union, intersection, difference, or symmetric difference to compare groups.
- Use a list or tuple instead when order, indexing, or duplicate items matter.