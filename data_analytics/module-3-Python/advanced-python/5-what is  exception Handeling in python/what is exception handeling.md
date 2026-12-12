# what is exception handling in python  ?

## exception handling

1. Exception handling is a process of code execution 
2. Exception handling is check unexpected error execution and used to controlled it via Exception handling
3. It enable to programme to detect errors ,manage them properly and continue execution properly via Exception handling
4. Exception handling are used to handle run time error 
5. Its also improve the readability of programmes there we used Exception handling

**syntax of Exception handling**
```
try:
  #code 
except SomeException:
  #code 
else:
  #code 
finally:
  #code

```


**examples**
```
n=10
try:
  res=n/0
except ZeroDivisionError:
  print('Can't be divided by zero')


or


try:
 n=20
 res=100 / n 
except ZeroDivisionError:
    print("you can't divide by zero") 
except ValueError:
    print("Enter a valid number")
else:
    print('Result is :',res)
finally:
    print('Execution completed')

```


# raise Exceptions :

1. we raise Exception using 'raise' keyword 
2. we select raise using built-in exceptions ValueError in exceptions handeling 

**syntax**

```
try:
 #code 
except:
 #code

```

# examples 

```

def set(age):
    if age<0:
        raise ValueError("Age can not be negative")
    print(f"Age set to {age}")

try:
   set(0)
except ValueError as e:
    print(e)    

```