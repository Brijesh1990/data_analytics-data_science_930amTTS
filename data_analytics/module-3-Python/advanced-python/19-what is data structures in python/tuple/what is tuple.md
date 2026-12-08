# What is a tuple in Python?

A tuple is an ordered collection of items used to store one or more values in a single variable.

1. Tuples are immutable: their items cannot be added, removed, or changed after creation.
2. A tuple can store strings, numbers, lists, dictionaries, tuples, and other Python objects.
3. Tuple items are ordered and have an index starting from `0`.
4. A tuple allows duplicate values.
5. A tuple is denoted by comma-separated values inside parentheses `()`.
6. A tuple can also be created using the built-in `tuple()` constructor.

## Creating a tuple

### Empty tuple

```python
empty_tuple = ()
print(empty_tuple)
print(type(empty_tuple))
```

### Tuple with items

```python
numbers = (10, 20, 30, 40)
names = ("Rajesh", "Brijesh", "Umesh")
mixed = (10, "Python", 8.5, True)

print(numbers)
print(names)
print(mixed)
```

### Tuple without parentheses

Python automatically creates a tuple when comma-separated values are assigned.

```python
colors = "red", "green", "blue"
print(colors)
print(type(colors))
```

### Tuple with one item

A comma is required for a tuple with one item.

```python
single_item = ("Python",)
not_a_tuple = ("Python")

print(single_item)
print(type(single_item))

print(not_a_tuple)
print(type(not_a_tuple))
```

### Tuple using the constructor

```python
tuple_from_list = tuple([1, 2, 3])
tuple_from_string = tuple("Python")
tuple_from_range = tuple(range(1, 6))

print(tuple_from_list)
print(tuple_from_string)
print(tuple_from_range)
```

## Tuple indexing

Every tuple item has a position called an index.

```python
languages = ("Python", "Java", "C++", "JavaScript")

print(languages[0])
print(languages[2])
print(languages[-1])
print(languages[-2])
```

| Item | Index | Negative index |
|---|---:|---:|
| `"Python"` | `0` | `-4` |
| `"Java"` | `1` | `-3` |
| `"C++"` | `2` | `-2` |
| `"JavaScript"` | `3` | `-1` |

An index outside the tuple range produces an `IndexError`.

```python
numbers = (10, 20, 30)

# print(numbers[3])  # IndexError: tuple index out of range
```

## Tuple slicing

Slicing creates a new tuple.

```python
numbers = (10, 20, 30, 40, 50)

print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[-3:])
print(numbers[::-1])
```

## Tuple length

The `len()` function returns the number of items.

```python
values = (10, 20, 30, 40)
print(len(values))
```

## Tuple iteration

### Using a `for` loop

```python
fruits = ("apple", "banana", "mango")

for fruit in fruits:
    print(fruit)
```

### Using `enumerate()`

```python
for index, fruit in enumerate(fruits):
    print(index, fruit)
```

### Using a `while` loop

```python
index = 0

while index < len(fruits):
    print(fruits[index])
    index += 1
```

## Tuple unpacking

Tuple unpacking assigns tuple items to variables.

```python
person = ("Rahul", 25, "Developer")

name, age, job = person
print(name)
print(age)
print(job)
```

The number of variables must match the number of tuple items.

```python
numbers = (1, 2, 3)

first, *middle, last = numbers
print(first)
print(middle)
print(last)
```

Tuple values can also be returned from a function.

```python
def get_coordinates():
    return 10, 20

x, y = get_coordinates()
print(x, y)
```

## Updating tuple values

You cannot directly change a tuple item.

```python
numbers = (10, 20, 30)

# numbers[1] = 25  # TypeError: 'tuple' object does not support item assignment
```

To update a value, convert the tuple to a list, change it, and convert it back to a tuple.

```python
numbers = (10, 20, 30)
number_list = list(numbers)
number_list[1] = 25
numbers = tuple(number_list)

print(numbers)
```

## Tuple concatenation

The `+` operator joins two tuples.

```python
tuple1 = (1, 2)
tuple2 = (3, 4)
result = tuple1 + tuple2

print(result)
```

## Tuple repetition

The `*` operator repeats tuple items.

```python
numbers = ("Python",) * 3
print(numbers)
```

## Tuple membership

The `in` and `not in` operators check whether an item exists.

```python
numbers = (10, 20, 30)

print(20 in numbers)
print(40 in numbers)
print(40 not in numbers)
```

## Tuple methods

Tuples provide only two built-in methods.

### `count()`

`count(value)` returns the number of times a value occurs.

```python
numbers = (10, 20, 10, 30, 10)

print(numbers.count(10))
print(numbers.count(20))
```

### `index()`

`index(value)` returns the index of the first occurrence of a value.

```python
numbers = (10, 20, 30, 20)

print(numbers.index(20))
print(numbers.index(30))
```

If the value does not exist, `index()` raises a `ValueError`.

```python
numbers = (10, 20, 30)

# print(numbers.index(40))  # ValueError: tuple.index(x): x not in tuple
```

## Common tuple operations

```python
numbers = (40, 10, 30, 20)

print(len(numbers))
print(max(numbers))
print(min(numbers))
print(sum(numbers))
print(sorted(numbers))
```

To remove duplicates, convert the tuple to a set.

```python
numbers = (10, 20, 10, 30, 20)
unique_numbers = tuple(set(numbers))

print(unique_numbers)
```

## Nested tuples

A tuple can contain another tuple.

```python
students = (
    ("Rahul", 85),
    ("Priya", 92),
    ("Amit", 78),
)

print(students)
print(students[1])
print(students[1][0])
print(students[1][1])
```

## Tuple containing mutable items

The tuple itself is immutable, but a mutable item inside it can change.

```python
data = (10, [20, 30])

data[1].append(40)
print(data)

# data[0] = 100  # This is not allowed
```

## Tuple packing

Packing occurs when multiple values are assigned to one tuple variable.

```python
student = "Rahul", 20, "Python"
print(student)
```

## Tuple comparison

Tuples can be compared using equality and lexicographical order.

```python
print((1, 2) == (1, 2))
print((1, 2) == (2, 1))
print((1, 2) < (1, 3))
print(("apple", "banana") > ("apple", "orange"))
```

## Tuple with `enumerate()`

```python
subjects = ("Math", "Science", "English")

for position, subject in enumerate(subjects, start=1):
    print(position, subject)
```

## Named tuple

A named tuple creates a tuple with named fields. It is available from the `collections` module.

```python
from collections import namedtuple

Student = namedtuple("Student", ["name", "age", "course"])
student = Student("Rahul", 20, "Python")

print(student)
print(student.name)
print(student.age)
print(student.course)
print(student[0])
```

## Tuple as a dictionary key

Because a tuple is hashable when all its items are hashable, it can be used as a dictionary key.

```python
locations = {
    ("Ahmedabad", "India"): "Office",
    ("London", "UK"): "Branch",
}

print(locations[("Ahmedabad", "India")])
```

A tuple containing a list is unhashable and cannot be used as a dictionary key.

```python
# invalid_key = ([1, 2], "Python")
# result = {invalid_key: "value"}  # TypeError: unhashable type: 'list'
```

## Tuple and list

| Feature | Tuple | List |
|---|---|---|
| Syntax | `(1, 2, 3)` | `[1, 2, 3]` |
| Mutability | Immutable | Mutable |
| Allows change | No | Yes |
| Performance | Generally faster | Generally slower |
| Memory use | Generally less | Generally more |
| Methods | `count()`, `index()` | Many methods |
| Use case | Fixed data | Changing data |

Example:

```python
tuple_value = (10, 20, 30)
list_value = [10, 20, 30]

tuple_value = tuple_value + (40,)
# tuple_value[0] = 100  # Not allowed

list_value.append(40)
print(tuple_value)
print(list_value)
```

## Advantages of tuples

1. They protect fixed data from accidental modification.
2. They are faster than lists for read-only operations.
3. They can be used as dictionary keys when their contents are hashable.
4. They are suitable for representing records such as coordinates, dates, or database rows.
5. They can be unpacked easily into variables.

## Common tuple use cases

```python
# Coordinates
point = (12.9716, 77.5946)

# RGB color
red, green, blue = (255, 0, 128)

# Fixed configuration
database = ("localhost", 3306, "student_db")

print(point)
print(red, green, blue)
print(database)
```