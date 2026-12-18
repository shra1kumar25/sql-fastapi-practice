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
        cursor.execute("""
            SELECT
                users.name,
                courses.course_name
            FROM users
            FULL OUTER JOIN courses
            ON users.id = courses.user_id
            ORDER BY users.id NULLS LAST, courses.id
        """)

        for row in cursor.fetchall():
            print(row)