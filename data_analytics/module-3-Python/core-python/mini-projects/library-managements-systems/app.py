import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import sqlite3
conn=sqlite3.connect("lms_app_db.db")
print("database created successfully")

# create a tables inside of lms app database
cur=conn.cursor()
# create tables of books
cur.execute("""
           create table if not exists  book(
               bid integer primary key autoincrement,
               title text,
               refrenceid integer,
               issue_date text,
               status text
           ) 
            
            """)
conn.commit()
print("tables successfully created")


# insert data inside of book tables 

insertBooks=[
    (1,'3 mistake in my life',1001,'03-11/2026','issued'),
    
    (2,'2 mistake in my life',1002,'03-11/2026','pending'),
    
    (3,'3 idiots',1002,'03-11/2026','issued'),
    
    (4,'bhoot',1003,'03-11/2026','issued'),
    
    (5,'unconciuos minds',1004,'03-11/2026','pending')
    
]

cur.executemany("""
                insert or ignore into book(bid,title,refrenceid,issue_date,status) values(?,?,?,?,?)
                
                """, insertBooks)

conn.commit()
print('Books successfully added')

print("\n ===============display all books informations=================")
# display the data 
select="select * from book"
df=pd.read_sql(select,conn)
print(df)

conn.close()