
import os
import psycopg

# Database connection
with psycopg.connect(
    dbname="sql_practice",
    user="postgres",
    password=os.getenv("PGPASSWORD"),
    host="localhost",
    port=5432
) as conn:

    with conn.cursor() as cursor:

        # CROSS JOIN: Combine every user with every course
        cursor.execute("""
            SELECT
                users.name,
                courses.course_name
            FROM users
            CROSS JOIN courses
            ORDER BY users.id, courses.id
        """)

        # Display results
        print("CROSS JOIN Results:")

        for row in cursor.fetchall():
            print(row)
