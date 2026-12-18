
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

        # CASE: Categorize users based on age
        cursor.execute("""
            SELECT
                name,
                age,
                CASE
                    WHEN age < 18 THEN 'Minor'
                    WHEN age >= 18 AND age < 25 THEN 'Young Adult'
                    ELSE 'Adult'
                END AS age_category
            FROM users
            ORDER BY id
        """)

        print("User Age Categories:")

        for row in cursor.fetchall():
            print(row)
