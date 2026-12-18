
import os
import psycopg

with psycopg.connect(
    dbname="sql_practice",
    user="postgres",
    password=os.getenv("PGPASSWORD"),
    host="localhost",
    port=5432
) as conn:

    with conn.cursor() as cursor:

        # Create employees table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100)
            )
        """)

        # Add manager_id if it does not exist
        cursor.execute("""
            ALTER TABLE employees
            ADD COLUMN IF NOT EXISTS manager_id INTEGER
            REFERENCES employees(id)
        """)

        # Insert sample employees without duplicates
        cursor.execute("""
            INSERT INTO employees (name, manager_id)
            SELECT data.name, data.manager_id
            FROM (VALUES
                ('John', NULL),
                ('Alice', 1),
                ('Bob', 1),
                ('David', 2)
            ) AS data(name, manager_id)
            WHERE NOT EXISTS (
                SELECT 1
                FROM employees
                WHERE employees.name = data.name
            )
        """)

        # SELF JOIN: employees table joins itself
        cursor.execute("""
            SELECT
                employee.name AS employee,
                manager.name AS manager
            FROM employees AS employee
            LEFT JOIN employees AS manager
            ON employee.manager_id = manager.id
            ORDER BY employee.id
        """)

        for row in cursor.fetchall():
            print(row)
