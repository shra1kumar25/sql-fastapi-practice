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
            CREATE TABLE IF NOT EXISTS user_courses (
                user_id INTEGER PRIMARY KEY REFERENCES users(id),
                course VARCHAR(100)
            )
        """)

        cursor.execute("""
            INSERT INTO user_courses (user_id, course)
            VALUES
                (1, 'Python'),
                (2, 'FastAPI'),
                (3, 'DevOps')
            ON CONFLICT (user_id)
            DO UPDATE SET course = EXCLUDED.course
        """)

        cursor.execute("""
            SELECT
                users.id,
                users.name,
                user_courses.course
            FROM users
            INNER JOIN user_courses
            ON users.id = user_courses.user_id
            ORDER BY users.id
        """)

        for row in cursor.fetchall():
            print(row)