# if :if is executed when condition is true 
# syntax 

# if condition:
#     statements
# a=10
# b=5
# if a>b:
#     print("a is greater than b")

# a=5
# b=15
# if a>b:
#     print("a is greater than b")
 
 
# if else :if is executed when condition is true if is false else is executed
 
# syntax 
# if condition:
#     statements
# else:
#     statements1

# a=10
# b=15
# if a>b:
#     print("a is greater than b")
# else:
#     print("a is less than b")


# email=input("Enter your email :")
# pwd=input("Enter your password :")

# if email=='developer@gmail.com' and pwd=='dev123':
#     print('you are successfully logged In as Developer')
# else:
#     print('you enter a wrong credentials try again')

# w.a.p to check odd or even  
# number=int(input("Enter your numbers :"))
# if number%2==0:
#     print("This is a even number")
# else: 
#     print("This is a odd number")


# w.a.p to print a years is leap year or not 

# year=int(input("Enter your Years :"))
# if year%4==0:
#     print("This is a Leap years")
# else: 
#     print("This is a not leap year")



# nested if : if within another if i.e called nested if 
# syntax 

# if condition:
#     if condition:
#         statements
# else:
#     statements

# a=10
# b=5
# if a>b:
#     if a!=0 and b!=0:
#         print("a is greater than b and both are positive numbers") 

# else:
#     print('a is less than b')


# if elif : if is executed when condition is true elif is executed to check multiple true condition if elif is false else is executed

# syntax :
    
# if condition:
#     statements
# elif condition:
#     statements
# elif condition:
#     statements
# elif condition:
#     statements
# else:
#     statements

# a=50
# b=50
# if a>b:
#     print("a is greater than b")
# elif b>a:
#     print("b is greater than a")
# else:
#     print("a and b both are equal")

# a=int(input("enter a values :"))
# b=int(input("enter b values :"))

# if a>b:
#     print("a is greater than b")
# elif b>a:
#     print("b is greater than a")
# else:
#     print("a and b both are equal")



# w.a.p to logged in with multiple users with choice based 

print("=========================================================")
print("            choice base multiple Login systems                ")
print("=========================================================")

print("1. Login as Admin")
print("2. Login as Developer")
print("3. Login as Faculty")
print("4. Login as Manager")
print("5. Login as Team Leader")
print("6. Exit")

# check multiple with choices 

while True:
    choice=int(input("Enter your choice :"))
    if choice==1:
        email=input("Enter your email :")
        pwd=input("Enter your password :")
        if email=='admin@gmail.com' and pwd=='admin123':
            print('you are Logged in as Admin')
    
    elif choice==2:
            email=input("Enter your email :")
            pwd=input("Enter your password :")
            if email=='dev@gmail.com' and pwd=='dev123':
                print('you are Logged in as Developer')
    elif choice==3:
            email=input("Enter your email :")
            pwd=input("Enter your password :")
            if email=='fac@gmail.com' and pwd=='fac123':
                print('you are Logged in as Faculty')
    elif choice==4:
            email=input("Enter your email :")
            pwd=input("Enter your password :")
            if email=='manager@gmail.com' and pwd=='manager123':
                print('you are Logged in as Manager')
    
    
    elif choice==5:
            email=input("Enter your email :")
            pwd=input("Enter your password :")
            if email=='leader@gmail.com' and pwd=='leader123':
                print('you are Logged in as Team Leader')
                
    elif choice==6:
        print("you select wrong choice")
        break
    
    else:
        print("you entered wrong email and password try again")

           
        