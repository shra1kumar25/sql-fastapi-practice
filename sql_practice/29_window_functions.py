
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

        # ROW_NUMBER: Assigns a unique sequential number
        cursor.execute("""
            SELECT
                name,
                age,
                ROW_NUMBER() OVER (ORDER BY age DESC) AS row_num
            FROM users
        """)

        print("\nROW_NUMBER:")
        for row in cursor.fetchall():
            print(row)

        # RANK: Gives the same rank to ties, leaving gaps
        cursor.execute("""
            SELECT
                name,
                age,
                RANK() OVER (ORDER BY age DESC) AS user_rank
            FROM users
        """)

        print("\nRANK:")
        for row in cursor.fetchall():
            print(row)

        # DENSE_RANK: Gives the same rank to ties without gaps
        cursor.execute("""
            SELECT
                name,
                age,
                DENSE_RANK() OVER (ORDER BY age DESC) AS dense_rank
            FROM users
        """)

        print("\nDENSE_RANK:")
        for row in cursor.fetchall():
            print(row)
