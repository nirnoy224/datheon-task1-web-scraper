import sqlite3
import csv
import os

# Database configuration
DATABASE_NAME = "internship_data.db"

# Create database connection
def create_connection():
    conn = sqlite3.connect(DATABASE_NAME)
    return conn

print("Database Loader Started!")
# Create database table
def create_table(conn):
    query = """
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        age INTEGER,
        salary REAL,
        city TEXT
    )
    """
    conn.execute(query)
    conn.commit()
    print("Employees table created successfully!")
    # Insert or Update employee records
def upsert_employee(conn, employee):
    query = """
    INSERT INTO employees (name, age, salary, city)
    VALUES (?, ?, ?, ?)
    ON CONFLICT(name)
    DO UPDATE SET
        age = excluded.age,
        salary = excluded.salary,
        city = excluded.city
    """
    conn.execute(query, employee)
    conn.commit()
    print("Employee record inserted or updated!")
    # Load data from CSV file
def load_csv_data(conn, filename):
    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            employee = (
                row["name"],
                int(row["age"]),
                float(row["salary"]),
                row["city"]
            )
            upsert_employee(conn, employee)

    print("CSV data loaded successfully!")
def main():
        conn = create_connection()
        create_table(conn)
        load_csv_data(conn, "employees.csv")
        conn.close()
        print("Database ingestion completed!")

if __name__ == "__main__":
    main()