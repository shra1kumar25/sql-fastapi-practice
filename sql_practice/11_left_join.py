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
            INSERT INTO users (name, age, gender)
            VALUES ('D', 30, 'M')
            RETURNING id
        """)

        new_user_id = cursor.fetchone()[0]

        cursor.execute("""
            SELECT
                users.id,
                users.name,
                user_courses.course
            FROM users
            LEFT JOIN user_courses
            ON users.id = user_courses.user_id
            ORDER BY users.id
        """)

        for row in cursor.fetchall():
            print(row)

    conn.rollback()