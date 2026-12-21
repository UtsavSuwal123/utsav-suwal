import sqlite3

# Database Path
db_path = r"student_info.db"

# Connect to Database
conection = sqlite3.connect(db_path)

# Create Cursor
cursor = conection.cursor()


# ==========================
# Create Table
# ==========================
SQL = '''
CREATE TABLE IF NOT EXISTS student (
    s_no INTEGER,
    name TEXT,
    class INTEGER
);
'''

cursor.execute(SQL)


# ==========================
# Insert Single Record
# ==========================
INSERT_SQL = '''
INSERT INTO student(s_no, name, class)
VALUES (1, 'Utsav', 12);
'''

cursor.execute(INSERT_SQL)


# ==========================
# Insert Multiple Records
# ==========================
data_to_insert = [
    [2, 'Ram', 3],
    [1, 'Alex', 4]
]

INSERT_SQL = '''
INSERT INTO student(s_no, name, class)
VALUES (?, ?, ?);
'''

cursor.executemany(INSERT_SQL, data_to_insert)


# Save Changes
conection.commit()


# ==========================
# Display All Records
# ==========================
SELECT_SQL = '''
SELECT * FROM student;
'''

cursor.execute(SELECT_SQL)

result = cursor.fetchall()

print(result)


# ==========================
# Search by Name
# ==========================
user_name = 'Rabindra'

SELECT_SQL = f'''
SELECT * FROM student
WHERE name = '{user_name}';
'''

cursor.execute(SELECT_SQL)

result = cursor.fetchall()

print(result)


# Close Database Connection
conection.close()