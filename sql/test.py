import sqlite3
data_path=r'student_info.db'
connection=sqlite3.connect(data_path)
cursor=connection.cursor()
SQL="""
CREATE TABLE IF NOT EXISTS Champion(s_n integer,name text,roll integer);
"""
cursor.execute(SQL)
connection.commit()

