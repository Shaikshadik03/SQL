import csv
import sqlite3

conn = sqlite3.connect("college.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS students")
cur.execute("""
    CREATE TABLE students (
        id INTEGER PRIMARY KEY,
        name TEXT,
        branch TEXT,
        marks INTEGER
    )
""")

with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        cur.execute(
            "INSERT INTO students (id, name, branch, marks) VALUES (?, ?, ?, ?)",
            (int(row["id"]), row["name"], row["branch"], int(row["marks"]))
        )

conn.commit()

# Your first SQL query!
cur.execute("SELECT name, branch, marks FROM students WHERE marks >= 80 ORDER BY marks DESC")
for row in cur.fetchall():
    print(row)

conn.close()