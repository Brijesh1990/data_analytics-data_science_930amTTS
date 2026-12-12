# what is file handling in python ?

## file handling

1. file handling used in python to open file | closed file | read file | write on external file in python 
2. file handling is used some mode to read | write | append some text on external file 
3. file handling are used to write on some external files that are excel | text | csv | json etc 
4. file handling are used to access external files in python 
5. file handling are used to create external files also 
6. file handling are also change the file name 
7. file handling are used to remove files from directory 


# file handling are used some method

1. open(): open a file 
2. read(): read a file 
3. write(): write on file 
4. close(): close a file 
5. with(): start or open a file its automatically closed files also 
6. mode : check a file mode

# file handling mode 

1. r : read only file if files does not exist can't create a new file
2. w : write only file if files does not exist  create a new file
3. r+ : read | write on file if files does not exist can't create a new file
4. w+ : write | read only file if files does not exist  create a new file
5. a : append a text on file  e if files does not exist  create a new file
6. a+ : read | append only file if files does not exist  create a new file

# examples 


```
# open a file 
# file=open("tuple.txt","r")
# if file.mode=="r":
#     print("sorry file can not be opened")
# else:
#     print("file does not exist")

file=open("tuple.txt","w")
if file.mode=="w":
    print("file successfully opened")
else:
    print("file does not exist")
    
file.close()

```

# examples 

```
# with are automatically open file and closed file pointer
with open("list.txt","w") as file:
    if file.mode=='w':
        print("file successfully created")
    else:
        print("file does not exist")
        
```