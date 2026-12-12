# with are automatically open file and closed file pointer
with open("list.txt","w") as file:
    if file.mode=='w':
        print("file successfully created")
    else:
        print("file does not exist")
        