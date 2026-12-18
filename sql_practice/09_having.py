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
        cursor.execute(
            """
            SELECT
                gender,
                COUNT(*) AS total_users,
                AVG(age) AS average_age
            FROM users
            GROUP BY gender
            HAVING COUNT(*) > 1
            ORDER BY gender
            """
        )

        results = cursor.fetchall()

        for row in results:
            print(row)