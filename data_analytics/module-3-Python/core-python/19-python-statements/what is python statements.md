# what is python statements ?
1. python statements checked true and false there we used conditional statements

2. python statements checked and print numbers of iterations again and again there we used looping statements

3. python statements also used control flow statements break | continue 

# types of python statements 

1. conditional statements 
2. looping statements 
3. control flow statements 


# conditionals statements 

1. where we check true and false there we used conditional statements 
2. we used some types of conditional statements in python 

# types of conditional statements ?

1. if 
2. if else 
3. nested if 
4. if elif
5. switch(python is not supported)

# looping statements ? 

1. loop are used to print number of iteration again and again there we used loop 
2. loop is used to print or repeated data more than once times applied a loop

# types of loop ?

1. for loop 
2. while loop 
3. do while (python does not support do while)

# for loop

1. for loop are executed when condition is true
2. for loop are initialized check condition if condition is true for loop executed 

**syntax**
```
for variables in range: 
    statements

```

**examples of for loop**
```
# # for loop
# 1. for loop are executed when condition is true
# 2. for loop are initialized check condition if condition is true for loop executed 

# **syntax**
# ```
# for variables in range: 
#     statements

# ```

# w.a.p to print 0 to 9 numbers 
# loop applied 

# for i in range(0,10):
#     print(i)

# for i in range(0,10):
#     print(i, end=" ")

# for i in range(0,10):
#     print(i,"\n")

employee={
    id:1,
    "name":"brijesh",
    "age":36,
    "dep":"IT",
    "field":"Teaching"
}
# print(employee)
# print(type(employee))

# iterate a dict

# for emp in employee:
#     print(emp)

# for emp in employee.values():
#     print(emp)

# for emp in employee.items():
#     print(emp)

# for emp in employee.keys():
#     print(emp)
#     print(type(emp))

# for emp in employee.values():
#     print(emp)
#     print(type(emp))

```

# while loop : 
1. while is executed when condition is true
2. while loop check condition if it is true executed 

**syntax**

```
intialized variable
while (condition):
  statements
  increment/decrement

```

**examples**

```

# false 
# i=0
# while i>10:
#     print(i)
#     i=i+1

# true
# i=0
# while i<10:
#     print(i)
#     i=i+1

# i=0
# while i<=10:
#     print(i)
#     i=i+1

```

# control flow statements 

1. loop control flow statements are used 
2. break : break the loop does not executed continue
3. continue : continue the loop only skip one iterations

**examples**

```
# i=0
# while i<=20:
#     if i==11:
#         break
#     print(i)
#     i=i+1
    
    

# i=0
# while i<=20:
#     if i==11 or i==15 or i==20:
#         i=i+1
#         continue
#     print(i)
#     i=i+1
    

# for i in range(0,21):
#     if i==11:
#         break
#     print(i)

# for i in range(0,21):
#     if i==11 or i==15 or i==20:
#         continue
#     print(i)
    
```