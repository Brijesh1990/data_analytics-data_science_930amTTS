# defined function 

# def set(age):
#     if age<0:
#         raise ValueError("Age can not be negative")
#     print(f"Age set to {age}")

# try:
#    set(-5)
# except ValueError as e:
#     print(e)



# def set(age):
#     if age<0:
#         raise ValueError("Age can not be negative")
#     print(f"Age set to {age}")

# try:
#    set(5)
# except ValueError as e:
#     print(e)       




# def set(age):
#     if age<0:
#         raise ValueError("Age can not be negative")
#     print(f"Age set to {age}")

# try:
#    set(0)
# except ValueError as e:
#     print(e)    


def set(age):
    if age<0:
        raise ValueError("Age can not be negative")
    print(f"Age set to {age}")

try:
   set(-2)
except ValueError as e:
    print(e)    