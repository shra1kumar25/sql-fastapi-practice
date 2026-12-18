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
            DELETE FROM users
            WHERE id = %s
            RETURNING *
            """,
            (5,)
        )

        deleted_user = cursor.fetchone()

        print("Deleted user:", deleted_user)
