print("hello world")
print("hey all")

import sqlite3

# connect to database (creates file if not exists)
conn = sqlite3.connect("test.db")
cursor = conn.cursor()

# create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER
)
""")

# insert data
cursor.execute("INSERT INTO students(name, age) VALUES (?, ?)", ("Shwetha", 20))

# save changes
conn.commit()

# fetch data
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()

print("Stored data:")
for row in rows:
    print(row)

# close connection
conn.close()