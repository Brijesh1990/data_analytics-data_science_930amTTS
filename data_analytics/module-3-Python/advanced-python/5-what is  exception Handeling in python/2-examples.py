# syntax 

# try:
#   #code 
# except SomeException:
#   #code 
# else:
#   #code 
# finally:
#   #code

# try : runs the risky code that might cause an error
# except:catches and handles the error if any one occurs
# else:executes only if no exception occurs in try
# finally: runs regardless of what happens useful for cleanup tasks like closing file or connections
# try:
#  n=0
#  res=100 / n 
# except ZeroDivisionError:
#     print("you can't divide by zero") 
# except ValueError:
#     print("Enter a valid number")
# else:
#     print('Result is :',res)
# finally:
#     print('Execution completed')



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