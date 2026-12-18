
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

        # Create a CTE to calculate average age
        cursor.execute("""
            WITH average_age AS (
                SELECT AVG(age) AS avg_age
                FROM users
            )
            SELECT
                name,
                age
            FROM users
            WHERE age > (
                SELECT avg_age FROM average_age
            )
            ORDER BY age DESC
        """)

        print("Users older than average age:")

        for row in cursor.fetchall():
            print(row)
