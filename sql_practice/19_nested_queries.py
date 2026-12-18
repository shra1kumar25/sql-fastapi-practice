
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

        # IN: Find users who have matching courses
        cursor.execute("""
            SELECT name
            FROM users
            WHERE id IN (
                SELECT user_id
                FROM courses
                WHERE user_id IS NOT NULL
            )
            ORDER BY name
        """)

        print("Users with courses using IN:")

        for row in cursor.fetchall():
            print(row)

        # EXISTS: Check whether a matching course exists
        cursor.execute("""
            SELECT u.name
            FROM users AS u
            WHERE EXISTS (
                SELECT 1
                FROM courses AS c
                WHERE c.user_id = u.id
            )
            ORDER BY u.name
        """)

        print("\nUsers with courses using EXISTS:")

        for row in cursor.fetchall():
            print(row)
