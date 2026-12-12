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
