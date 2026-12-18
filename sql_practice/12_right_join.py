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
            CREATE TABLE IF NOT EXISTS courses (
                id SERIAL PRIMARY KEY,
                course_name VARCHAR(100)
            )
        """)

        cursor.execute("""
            ALTER TABLE courses
            ADD COLUMN IF NOT EXISTS user_id INTEGER REFERENCES users(id)
        """)

        cursor.execute("""
            INSERT INTO courses (course_name, user_id)
            SELECT data.course_name, data.user_id
            FROM (VALUES
                ('Python', 1),
                ('FastAPI', 2),
                ('DevOps', 3),
                ('Data Science', NULL)
            ) AS data(course_name, user_id)
            WHERE NOT EXISTS (
                SELECT 1 FROM courses
                WHERE courses.course_name = data.course_name
            )
        """)

        cursor.execute("""
            UPDATE courses
            SET user_id = CASE course_name
                WHEN 'Python' THEN 1
                WHEN 'FastAPI' THEN 2
                WHEN 'DevOps' THEN 3
                ELSE NULL
            END
            WHERE course_name IN ('Python', 'FastAPI', 'DevOps', 'Data Science')
        """)

        cursor.execute("""
            SELECT users.name, courses.course_name
            FROM users
            RIGHT JOIN courses
            ON users.id = courses.user_id
            ORDER BY courses.id
        """)

        for row in cursor.fetchall():
            print(row)