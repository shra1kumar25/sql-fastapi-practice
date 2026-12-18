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
            INSERT INTO users (name, age, gender)
            VALUES (%s, %s, %s)
            RETURNING *
            """,
            ("Rahul", 25, "M")
        )

        new_user = cursor.fetchone()

        print("Inserted user:", new_user)