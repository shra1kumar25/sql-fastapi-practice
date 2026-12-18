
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

        # UNION ALL keeps duplicate records
        cursor.execute("""
            SELECT name AS result FROM users
            UNION ALL
            SELECT course_name AS result FROM courses
            ORDER BY result
        """)

        print("UNION ALL Results:")

        for row in cursor.fetchall():
            print(row)
