import matplotlib.pyplot as plt
import pandas as pd 
import openpyxl

while True:
    print("==========================================")
    print("============Employee salary Management App")
    print("==========================================")
    print("Press : 1 for Total count of Employee")
    print("Press : 2 for Sum of  Employee Salary")
    print("Press : 3 for Max  of Employee Salary")
    print("Press : 4 for Min  of Employee Salary")
    print("Press : 5 for Average  of Employee Salary")
    print("Press : 6 Department wise Total sum of Employee salary")
    print("Press : 7 Exit")
    
    choice=int(input("Enter your choice :"))
    # read excel content
    df=pd.read_excel("employeesalary.xlsx", engine="openpyxl")
    print(df)
    if choice==1:
        print("===============================================")
        print("Total count of employees is :",df["Id"].count())
        print("===============================================")
    elif choice==2:
        print("===============================================")
        print("Total sum of employees salary is :",df["salary"].sum())
        print("===============================================")
    elif choice==3:
        print("===============================================")
        print("Max  of employees salary is :",df["salary"].max())            
        print("===============================================")
    elif choice==4:
        print("===============================================")
        print("Min  of employees salary is :",df["salary"].min())            
        print("===============================================")
    elif choice==5:
        print("===============================================")
        print("Average  of employees salary is :",df["salary"].mean())            
        print("===============================================")
    elif choice==6:
        print("===============================================")
        print("Department wise  employees sum of salary is :",df.groupby("department")["salary"].sum())            
        print("===============================================")
    
    elif choice==7:
        print("THanks for used Our app")
        break
           