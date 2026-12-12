n=10
# try:
#   res=n/0
# except ZeroDivisionError:
#   print('Cant be divided by zero')

try:
  res=n/2
  print(res)
except ZeroDivisionError:
  print('Cant be divided by zero')