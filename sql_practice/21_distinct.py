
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

        # DISTINCT: Retrieve unique genders
        cursor.execute("""
            SELECT DISTINCT gender
            FROM users
            ORDER BY gender
        """)

        print("Unique Genders:")

        for row in cursor.fetchall():
            print(row)
