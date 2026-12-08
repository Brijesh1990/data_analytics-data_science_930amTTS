# empty tuple
# empty_tuple = ()
# print(empty_tuple)
# print(type(empty_tuple))

# defined tuple as constructor 
# empty_tuple =tuple()
# print(empty_tuple)
# print(type(empty_tuple))

# as a constructor
# empty_tuple =tuple(("brijesh","rajesh","girijesh","rupesh","nimesh"))
# print(empty_tuple)
# print(type(empty_tuple))

# as without constructor 
# empty_tuple =("brijesh","rajesh","girijesh","rupesh","nimesh")
# print(empty_tuple)
# print(type(empty_tuple))
# print(empty_tuple[0])
# print(empty_tuple[3])
# print(empty_tuple[::-1])
# print(empty_tuple[0:-1])

# tuple stored every type of data 
# numbers = (10, 20, 30, 40)
# names = ("Rajesh", "Brijesh", "Umesh")
# mixed = (10, "Python", 8.5, True)
# print(numbers)
# print(names)
# print(mixed)

# # iterate a tuple 
# for i in mixed:
#     print(i)
#     print(type(i))

# Tuple without parentheses
# colors = "red", "green", "blue"
# print(colors)
# print(type(colors))

### Tuple with one item

# A comma is required for a tuple with one item.

# emp=("rajesh",)
# print(emp)
# print(type(emp))

### Tuple using the constructor

# tuple_from_list = tuple([1, 2, 3])
# tuple_from_string = tuple("Python")
# tuple_from_range = tuple(range(1, 6))

# print(tuple_from_list)
# print(tuple_from_string)
# print(tuple_from_range)


## Tuple indexing

# Every tuple item has a position called an index.

# languages = ("Python", "Java", "C++", "JavaScript")

# print(languages[0])
# print(languages[2])
# print(languages[-1])
# print(languages[-2])

# Slicing creates a new tuple.
# numbers = (10, 20, 30, 40, 50)
# print(numbers[1:4])
# print(numbers[:3])
# print(numbers[2:])
# print(numbers[-3:])
# print(numbers[::-1])


# inbuilt method used in tuple

# len() : find len of tuple
# values = (10, 20, 30, 40)
# print(len(values))

# Tuple unpacking assigns tuple items to variables.

# person = ("Rahul", 25, "Developer")
# name, age, job = person

# print(name)
# print(age)
# print(job)

numbers = (40, 10, 30, 20)
print(len(numbers))
print(max(numbers))
print(min(numbers))
print(sum(numbers))
print(sorted(numbers))