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
            UPDATE users
            SET age = %s
            WHERE id = %s
            RETURNING *
            """,
            (26, 5)
        )

        updated_user = cursor.fetchone()

        print("Updated user:", updated_user)