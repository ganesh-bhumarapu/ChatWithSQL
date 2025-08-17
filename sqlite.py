import sqlite3

## Connect to sqlite
connection=sqlite3.connect("student.db")

## Create a cursor object to insert record, create table
cursor=connection.cursor()

## Create the tables
table_info="""
Create table STUDENT(NAME VARCHAR(25), CLASS VARCHAR(25),
SECTION VARCHAR(25), MARKS INT)
"""

cursor.execute(table_info)

## Insert some records
cursor.execute('''Insert Into STUDENT values('Ganesh','Data Science','A',90)''')
cursor.execute('''Insert Into STUDENT values('Pranvik','Data Science','B',100)''')
cursor.execute('''Insert Into STUDENT values('Rithvik','Data Science','A',86)''')
cursor.execute('''Insert Into STUDENT values('Venkat','DEVOPS','A',50)''')
cursor.execute('''Insert Into STUDENT values('Geetika','DEVOPS','A',35)''')

## Display all the records
print("The inserted records are")
data=cursor.execute('''Select * from STUDENT''')
for row in data:
    print(row)

## Commit your changes in the database
connection.commit()
connection.close()
