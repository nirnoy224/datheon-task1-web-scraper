import sqlite3

conn = sqlite3.connect("internship_data.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM employees")

rows = cursor.fetchall()

print("Total employees:", len(rows))
print("\nEmployee Records:")

for row in rows:
    print(row)

conn.close()