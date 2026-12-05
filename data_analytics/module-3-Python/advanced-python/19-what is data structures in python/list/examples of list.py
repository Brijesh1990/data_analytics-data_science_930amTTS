# examples 
emp=["rajesh","brijesh","umesh"]
print(emp)
print(type(emp))
print(emp[0])
print(emp[1])
print(emp[2])

# iterate list applied loop 
print("===============iterate list====================")
for e in emp:
    print(e)
    print(type(e))
    
# slicing in list
print("===============slicing in list======================")
print(emp[1:0])
print(emp[0:-1])
print(emp[0::-1])
print(emp[::-1])
print(emp[0:-1])
print(emp[0:-2])

# list defined as constructor 
print("==================defined as constructor=====================")
employee=list(["brijesh",35,"IT","150 feet ring road rajkot","BBD"])
print(employee)
print(type(employee))
print(employee[0])
print(employee[0:-2])
print(employee[::-1]) 

# iterate
for em in employee:
    print(em) 
    print(type(em))
    

# list will stored multiple data key with value inside of dictionary
print("========inside of dictionary stored list===========")
import pandas as pd
data={
    
    "id":[1001,1002,1003,1004,1005,1006],
    "name":["brijesh","rajesh","deep","tej","megha","shrusti"],
    "age":[35,24,21,22,22,24],
    "salary":[115000,25000,24000,23000,24500,25500]
}
print(data)
print(data["id"])
print(data["name"])
print(data["age"])
print(data["salary"])

# find min | max | mean | sum | count all statistics calculations 
print("===========find max | min | avg | sum ==================")
# convert it in tabular formate 
df=pd.DataFrame(data)
print(df)
print("================== max values =========================")
print(df["salary"].max())
print("================== min values =========================")
print(df["salary"].min())
print("================== avg values =========================")
print(df["salary"].mean())
print("================== sum values =========================")
print(df["salary"].sum())

   

