import matplotlib.pyplot as plt 
import numpy as np
import pandas as pd

students ={
    "names": ["Alice", "Bob", "Charlie"],
    "scores": [85, 90, 78],
    "ages": [20, 21, 19],
    "salary": [30000, 40000, 35000]
}

print("==============display the data frame====================")
df=pd.DataFrame(students)
print(df)


# find the max salary and display the student name with max salary
max_salary = df["salary"].max()
print("==============display the student name with max salary====================")
max_salary_student = df[df["salary"] == max_salary]["names"].values[0]
print(max_salary_student)

# find the min salary and display the student name with min salary
min_salary = df["salary"].min()
print("==============display the student name with min salary====================")
min_salary_student = df[df["salary"] == min_salary]["names"].values[0]
print(min_salary_student)

# display the students name with there salary in pie chart
plt.pie(
    df["salary"],
    labels=df["names"],
    autopct='%1.1f%%'
)
plt.title("Students' Salaries")
plt.show()
