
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

        # Parent table with PRIMARY KEY and NOT NULL
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS constraint_courses_demo (
                id SERIAL PRIMARY KEY,
                course_name VARCHAR(100) NOT NULL
            )
        """)

        # Insert a sample course
        cursor.execute("""
            INSERT INTO constraint_courses_demo (id, course_name)
            VALUES (1, 'Python')
            ON CONFLICT (id) DO NOTHING
        """)

        # Child table demonstrating all five constraints
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS constraint_users_demo (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(255) UNIQUE,
                age INTEGER CHECK (age >= 18),
                course_id INTEGER REFERENCES constraint_courses_demo(id)
            )
        """)

        # Insert valid sample user
        cursor.execute("""
            INSERT INTO constraint_users_demo
                (name, email, age, course_id)
            VALUES
                ('Rahul', 'rahul_demo@example.com', 22, 1)
            ON CONFLICT (email) DO NOTHING
        """)

        # Display records
        cursor.execute("""
            SELECT * FROM constraint_users_demo
            ORDER BY id
        """)

        print("Constraint Demo Results:")

        for row in cursor.fetchall():
            print(row)
