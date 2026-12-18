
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

        # UNION combines results and removes duplicates
        cursor.execute("""
            SELECT name FROM users
            UNION
            SELECT course_name FROM courses
            ORDER BY name
        """)

        print("UNION Results:")

        for row in cursor.fetchall():
            print(row)
