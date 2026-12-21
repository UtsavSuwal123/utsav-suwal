with open(r'I:\sql\employee_info(1).csv','r') as f:
    reader=f.read()
print(reader)

import sqlite3
employee_info_path=r'student_info.db'
connection =sqlite3.connect(employee_info_path)
cursor=connection.cursor()
SQL="""
CREATE TABLE employee_info(Employee_ID integer,Name text,Department text,Position text,Salary integer);
"""
cursor.execute(SQL)
SELECT_SQL="""
SELECT * from employee_info;
"""
cursor.execute(SELECT_SQL)
