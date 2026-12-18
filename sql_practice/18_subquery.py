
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

        # Subquery: Find users older than average age
        cursor.execute("""
            SELECT name, age
            FROM users
            WHERE age > (
                SELECT AVG(age)
                FROM users
            )
            ORDER BY age
        """)

        print("Users older than average age:")

        for row in cursor.fetchall():
            print(row)
