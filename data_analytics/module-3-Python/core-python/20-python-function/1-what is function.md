# what is function in python ? 
1. A function is a block of code that can be completed any task i.e called function 
2. A function is a block of code 
3. A function had its body 
4. A function is declared in python via **def** keyword
5. A function is reusable 
6. A function name should never a reserved keyword
7. A function always return a single value

# how to defined function 

**syntax**
```
def functionname():
   statements
call a function

```
**examples**
```
# defined function 
def name():
    nm="my name is :Brijesh"
    print(nm)
# call a function 
name()

```

# A function return a single values

1. A function is return always single value

**syntax**

```
def functionname():
    return statements
call a function
```
**examples**
```
# return a function 
def add():
    a=int(input("Enter a values :"))
    b=int(input("Enter b values :"))
    c=a+b 
    return c #here function is terminated
# call a function 
print("Additions of numbers is :",add())
 
```

# what is  function scope ? 
1. A function scope is how to access function data 
2. A function scope is two types to access data 
3. **function scope** 
  - local scope variables
  - global scope variables

4. **local scope**
   
   - access data inside of function body i.e called local scope
   - **examples**

   ```
   # access as local
  def test():
    nm="my name is Brijesh"
    print(nm)
  test() 
  
  ```

5. **global scope**
   
   - access data anywhere of function body i.e called global scope
   - **examples**

   ```
  # access balance as global scope
  balance=15000
  def atm():
    global balance
    print("my bank balance is :",balance)
  atm()
  
  ```

# function are re-usable ? 

  1. A function is reusable one module to another module in python
  2. we can reused code one module to another module via function

**examples**

```
cal.py

# additions
def add():
    a=20
    b=10
    c=a+b 
    return c
# substraction
def subs():
    a=20
    b=10
    c=a-b 
    return c
# multiplication
def mult():
    a=20
    b=10
    c=a*b 
    return c
# divisions
def dv():
    a=20
    b=10
    c=a/b 
    return c
# modulas
def md():
    a=20
    b=10
    c=a%b 
    return c 

app.py

import calc
# additions
print("Additions of numbers is :",calc.add())
print("Substraction of numbers is :",calc.subs())
print("Multiplication of numbers is :",calc.mult())
print("Divisions of numbers is :",calc.dv())
print("Modulas of numbers is :",calc.md())


```

# types of function ? 
1. there are two types of function 

   - user defined function 
   - pre-defined function 

**examples of user define function**
1. which function is defined by user i.e called user defined function
 
```

def meet():
    fname="Rohan\n"
    lname="Pandya\n"
    age=34
    print(f"my firstname is : {fname}  My lastname is :  {lname}  my age is :{age}") 

meet()
```


**examples of pre-define function**
1. which function is defined by system used in python  i.e called pre-defined  function

```
str='i am deep'
res=str.upper()
print(res)

```
# how to call function ? 

- There are two way to call any function 
1. function call by value
2. function call by reference
