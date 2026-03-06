import sqlite3
import csv

# connect database
conn = sqlite3.connect("company.db")
cursor = conn.cursor()

# create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
id INTEGER,
name TEXT,
department TEXT,
salary INTEGER
)
""")

# load csv data
with open("dataset.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
        cursor.execute("INSERT INTO employees VALUES (?, ?, ?, ?)", row)

conn.commit()

# SQL analysis query
cursor.execute("""
SELECT department, AVG(salary)
FROM employees
GROUP BY department
""")

results = cursor.fetchall()

# create report
report = "Average Salary by Department\n\n"

for dept, avg_salary in results:
    report += f"{dept}: {avg_salary}\n"

print(report)

# save report
with open("report.txt", "w") as file:
    file.write(report)

conn.close()